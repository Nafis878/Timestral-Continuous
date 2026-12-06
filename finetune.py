"""Stage 2: fine-tune Timestral on the health-index (HI) series of a few training units.

For one data set: take `--n_units` training units (all if 0; the same reproducible subset as
`run_zero_shot.py --n_units N --unit_seed S`), fit the health index on them, and fine-tune Timestral to forecast
their HI series with the pinball loss on its 21 quantiles.

- Training series are out-of-fold: each unit's HI comes from a ridge fit on the other training units, so it is
  as noisy as the HI of a new unit (the in-sample HI of the training units is too clean).
- A training example is a cut point at a readout: context = the series up to it (at most --max_ctx grid steps),
  target = the next H steps (H as in run_zero_shot.py; steps after the end of the unit are not scored).
- The forward pass is the forecaster's own: one decode block, refined into the advancing frames exactly as at
  inference; with --covariates the top HI features are fed as past covariates, as in run_zero_shot.py.
- Random sign flips (context, covariates and target negated) match the symmetric averaging used at inference.
- Validation: pinball loss on fixed windows of the validation units, before training (= zero-shot) and every
  --val_every steps; the best checkpoint is kept (early stopping). If no step beats zero-shot, the zero-shot
  weights are saved and this is recorded.

Output: <out>/<data set>/<name>/ with config.json + model.safetensors (load with timestral-ft:<folder>) and
finetune.json (settings, losses). Evaluate with
  run_zero_shot.py --models "timestral-ft:<out>/{dataset}/<name>" --n_units N --unit_seed S [--covariates --smooth 10]
"""

import argparse
import json
import os
import shutil
import time

import numpy as np

from tcl import data as D
from tcl.forecasters import local_weights
from tcl.health import ALPHAS, ewma, fit_health_index  # noqa: F401  (ALPHAS documents the ridge grid)
from run_zero_shot import unit_grid
from tcl.cli import check_args


def ridge(units, cap, alpha):
    X = np.concatenate([u.X for u in units]).astype(np.float64)
    y = np.concatenate([np.minimum(u.rul_raw, cap) / cap for u in units]).astype(np.float64)
    mu = X.mean(0)
    A = np.c_[X - mu, np.ones(len(X))]
    reg = alpha * np.eye(A.shape[1])
    reg[-1, -1] = 0.0
    coef = np.linalg.solve(A.T @ A + reg, A.T @ y)
    w = coef[:-1]
    return w.astype(np.float32), float(coef[-1] - mu @ w)


def out_of_fold_series(ds, hi, k=5):
    """HI series of each training unit from a ridge fitted on the other folds (same ridge strength as `hi`)."""
    n = len(ds.train)
    k = max(2, min(k, n))
    folds = np.arange(n) % k
    out = [None] * n
    for f in range(k):
        rest = [u for u, g in zip(ds.train, folds) if g != f]
        w, b = ridge(rest, ds.cap, hi.alpha)
        for i in np.flatnonzero(folds == f):
            out[i] = ewma(ds.train[i].X @ w + b, hi.smooth)
    return out


def grid_units(units, series, dt, regular, cov_idx):
    """Per unit: (grid positions of readouts, HI on the grid, covariates on the grid or None)."""
    res = []
    for u, h in zip(units, series):
        g, s = unit_grid(u, h, dt, regular)
        c = None
        if cov_idx is not None:
            c = np.full((len(cov_idx), len(s)), np.nan, np.float32)
            c[:, g] = u.X[:, cov_idx].T
        res.append((g, s, c))
    return res


def windows(gu, H, min_ctx, max_ctx, rng, n=None):
    """Cut points (unit, end) at readouts with >= min_ctx readouts of context; n random ones (all if None)."""
    cand = [(i, int(g[j]) + 1) for i, (g, s, c) in enumerate(gu) for j in range(min_ctx - 1, len(g) - 1)]
    if n is not None:
        cand = [cand[k] for k in rng.choice(len(cand), size=n, replace=len(cand) < n)]
    return cand


def make_batch(gu, cuts, H, max_ctx, flip=None):
    T = max(min(end, max_ctx) for _, end in cuts)
    T = int(32 * np.ceil(T / 32))
    B = len(cuts)
    ctx = np.full((B, 1, T), np.nan, np.float32)
    tgt = np.full((B, H), np.nan, np.float32)
    cov = None
    if gu[0][2] is not None:
        cov = np.full((B, gu[0][2].shape[0], T), np.nan, np.float32)
    for b, (i, end) in enumerate(cuts):
        g, s, c = gu[i]
        beg = max(0, end - max_ctx)
        ctx[b, 0, T - (end - beg):] = s[beg:end]
        fut = s[end:end + H]
        tgt[b, :len(fut)] = fut
        if cov is not None:
            cov[b, :, T - (end - beg):] = c[:, beg:end]
    if flip is not None:
        sgn = np.where(flip, -1.0, 1.0).astype(np.float32)
        ctx *= sgn[:, None, None]
        tgt *= sgn[:, None]
        if cov is not None:
            cov *= sgn[:, None, None]
    return ctx, tgt, cov


def forward(tf, ctx, H, cov):
    """Quantiles (B, H, Q) exactly as TimestralForecaster._forecast_raw computes them, but with gradients."""
    import torch
    from timestral.model import ROLE_TARGET

    inputs, mask = tf._as_context(ctx, None)
    past = tf._as_covariates(cov, inputs.shape[0], inputs.shape[-1], "past_covariates") if cov is not None else None
    rows, m, role_ids, kf, kfm, n_tgt = tf._assemble_rows(inputs, mask, H, past, None)
    b, v, T = rows.shape
    rows2, m2 = rows.reshape(b * v, T), m.reshape(b * v, T)
    group_ids = torch.arange(b, device=rows.device).repeat_interleave(v)
    q = tf.model.predict_block(rows2, m2, group_ids, H // tf.patch_size, role_ids, kf, kfm)
    q = tf._refine_block(q, rows2, m2, None if role_ids is None else role_ids == ROLE_TARGET)
    return q.reshape(b, v, H, -1)[:, 0]


def pinball(q, y, levels):
    import torch
    obs = torch.isfinite(y)
    y0 = torch.where(obs, y, torch.zeros_like(y))[..., None]
    d = y0 - q
    lv = torch.as_tensor(levels, dtype=q.dtype, device=q.device)
    loss = torch.maximum(lv * d, (lv - 1.0) * d) * obs[..., None]
    return loss.sum() / (obs.sum() * len(levels)).clamp(min=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--out", required=True, help="root folder; the checkpoint goes to <out>/<data set>/<name>")
    ap.add_argument("--base", default="mistralai/Timestral-5M")
    ap.add_argument("--init", choices=["pretrained", "scratch"], default="pretrained",
                    help="scratch: the same architecture with random weights (the control for pretraining); "
                         "use a larger --lr and more --steps, e.g. 1e-3 and 3000")
    ap.add_argument("--warmup", type=int, default=20, help="linear learning-rate warm-up steps")
    ap.add_argument("--n_units", type=int, default=0, help="training units used (0 = all)")
    ap.add_argument("--unit_seed", type=int, default=0)
    ap.add_argument("--smooth", type=int, default=10, help="causal EWMA span of the HI (as run_zero_shot --smooth)")
    ap.add_argument("--covariates", action="store_true")
    ap.add_argument("--n_cov", type=int, default=8)
    ap.add_argument("--steps", type=int, default=600)
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--lr", type=float, default=5e-5)
    ap.add_argument("--weight_decay", type=float, default=0.01)
    ap.add_argument("--max_ctx", type=int, default=512, help="grid steps of context during fine-tuning")
    ap.add_argument("--min_ctx", type=int, default=8)
    ap.add_argument("--val_every", type=int, default=50)
    ap.add_argument("--val_windows", type=int, default=768)
    ap.add_argument("--patience", type=int, default=4, help="validations without improvement before stopping")
    ap.add_argument("--seed", type=int, default=0, help="training randomness (batches, flips)")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    check_args(a)

    import torch
    from safetensors.torch import save_file
    from timestral import TimestralForecaster as TF

    name = (a.base.split("/")[-1] + ("-scratch" if a.init == "scratch" else "-ft")
            + f"-n{a.n_units or 'all'}-u{a.unit_seed}"
            + ("+cov" if a.covariates else "") + (f"+ew{a.smooth}" if a.smooth > 1 else ""))
    odir = os.path.join(a.out, a.dataset, name)
    if os.path.exists(os.path.join(odir, "model.safetensors")) and not a.overwrite:
        print(f"[skip] {odir} exists")
        return
    torch.manual_seed(a.seed)
    rng = np.random.default_rng(a.seed)

    ds = D.subset_train(D.load(a.dataset), a.n_units, a.unit_seed)
    hi = fit_health_index(ds, smooth=a.smooth)
    H = int(32 * np.ceil((np.ceil(ds.cap / ds.dt) + 1) / 32))
    cov_idx = hi.top_features(min(a.n_cov, len(ds.features))) if a.covariates else None
    gu_tr = grid_units(ds.train, out_of_fold_series(ds, hi), ds.dt, ds.regular, cov_idx)
    gu_va = grid_units(ds.val, [hi.series(u.X) for u in ds.val], ds.dt, ds.regular, cov_idx)
    val_cuts = windows(gu_va, H, a.min_ctx, a.max_ctx, np.random.default_rng(1234), a.val_windows)
    train_cuts = windows(gu_tr, H, a.min_ctx, a.max_ctx, rng)
    print(f"{ds.summary()} | fine-tuning on {len(ds.train)} units ({len(train_cuts)} cut points), "
          f"{len(val_cuts)} validation windows, horizon {H}", flush=True)

    wdir = local_weights(a.base)
    tf = TF.from_pretrained(wdir, device=a.device)
    if a.init == "scratch":                       # same architecture and config, randomly initialised
        from timestral.model import TimestralModel
        fresh = TimestralModel(tf.model.config)   # the architecture's own (PyTorch default) initialisation
        with torch.no_grad():
            for p in fresh.parameters():          # the forecast query starts at exactly 0: break the symmetry
                if p.abs().sum() == 0 and p.dim() == 1 and p.numel() == tf.model.config.d_model:
                    p.normal_(0.0, 0.02)
        fresh.to(device=a.device, dtype=torch.float32)
        fresh.transformer.rope.rebuild_inv_freq()
        tf = TF(fresh.eval())
        print(f"  random initialisation ({sum(p.numel() for p in fresh.parameters()) / 1e6:.1f}M parameters)",
              flush=True)
    if a.covariates and not tf.supports_covariates:
        raise SystemExit(f"{a.base} cannot take covariates")
    model = tf.model
    levels = tf.quantile_levels

    def val_loss():
        model.eval()
        tot, n = 0.0, 0
        with torch.no_grad():
            for i in range(0, len(val_cuts), a.batch):
                cuts = val_cuts[i:i + a.batch]
                ctx, tgt, cov = make_batch(gu_va, cuts, H, a.max_ctx)
                q = forward(tf, ctx, H, cov)
                y = torch.as_tensor(tgt, device=q.device)
                tot += float(pinball(q, y, levels)) * len(cuts)
                n += len(cuts)
        return tot / max(n, 1)

    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=a.weight_decay)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1.0, (s + 1) / max(a.warmup, 1)))
    best = val_loss()
    zero_shot = best
    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
    best_step, bad, hist = 0, 0, [{"step": 0, "val": best}]
    print(f"  step 0 ({'zero-shot' if a.init == 'pretrained' else 'random weights'}): validation pinball "
          f"{best:.5f}", flush=True)
    t0, run = time.time(), []
    for step in range(1, a.steps + 1):
        model.train()
        cuts = [train_cuts[k] for k in rng.integers(0, len(train_cuts), a.batch)]
        ctx, tgt, cov = make_batch(gu_tr, cuts, H, a.max_ctx, flip=rng.random(len(cuts)) < 0.5)
        q = forward(tf, ctx, H, cov)
        loss = pinball(q, torch.as_tensor(tgt, device=q.device), levels)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
        run.append(float(loss.detach()))
        if step % a.val_every == 0 or step == a.steps:
            v = val_loss()
            hist.append({"step": step, "train": float(np.mean(run)), "val": v})
            run = []
            mark = ""
            if v < best - 1e-6:
                best, best_step, bad, mark = v, step, 0, " *"
                best_state = {k: t.detach().clone() for k, t in model.state_dict().items()}
            else:
                bad += 1
            print(f"  step {step}: train {hist[-1]['train']:.5f}, validation {v:.5f}{mark} "
                  f"({time.time() - t0:.0f}s)", flush=True)
            if bad >= a.patience:
                print(f"  early stop (no improvement in {a.patience} validations)", flush=True)
                break

    os.makedirs(odir, exist_ok=True)
    tmp = os.path.join(odir, "model.tmp.safetensors")
    save_file({k: v.detach().cpu().contiguous() for k, v in best_state.items()}, tmp)
    shutil.copyfile(os.path.join(wdir, "config.json"), os.path.join(odir, "config.json"))
    json.dump({"dataset": a.dataset, "base": a.base, "init": a.init, "n_units": len(ds.train), "unit_seed": a.unit_seed,
               "train_uids": [int(u.uid) for u in ds.train], "smooth": a.smooth, "covariates": a.covariates,
               "steps_run": hist[-1]["step"], "best_step": best_step, "val_zero_shot": zero_shot, "val_best": best,
               "improved": best_step > 0, "args": vars(a), "history": hist, "seconds": round(time.time() - t0, 1)},
              open(os.path.join(odir, "finetune.json"), "w"), indent=1)
    os.replace(tmp, os.path.join(odir, "model.safetensors"))
    print(f"saved {odir} (best step {best_step}; validation {zero_shot:.5f} -> {best:.5f})", flush=True)


if __name__ == "__main__":
    main()
