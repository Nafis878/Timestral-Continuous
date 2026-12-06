"""Stage 1: zero-shot RUL distributions from health-index forecasts, scored at every readout.

For every data set: fit the health index (HI) on training units, then for every readout of every validation and
test unit forecast HI over the horizon and turn the quantile forecast into a failure CDF by first passage
(tcl.rul). Results go to <out>/<dataset>/<split>__<model>.npz (resumable: existing files are skipped).

  python run_zero_shot.py --datasets CMAPSS-FD001 PHM08 SCANIA \
      --models drift30 hi-direct timestral:mistralai/Timestral-5M timestral:mistralai/Timestral-209M \
      --out results/zero_shot

Models: timestral:<hub repo> (add --covariates to also feed the top sensors as past covariates), drift<W>,
naive, hi-direct (the HI read as RUL without forecasting: the regression ablation), wiener, chronos:<hub repo>,
and rulix (the RULix foundation model on the raw sensors; see tcl/rulix_baseline.py).
"""

import argparse
import gc
import json
import os
import sys
import time

import numpy as np

from tcl import data as D
from tcl.forecasters import load_forecaster
from tcl.health import fit_health_index
from tcl.rul import failure_cdf, grid
from tcl.cli import check_args

CHUNK = 4096                                            # rows per failure-CDF chunk (keeps float64 copies small)


def label(spec, cov, smooth=0):
    if spec.startswith("timestral-ft:"):                 # the fine-tuned checkpoint's folder name
        s = os.path.basename(spec.rstrip("/").split(":", 1)[1])
        return s                                          # its name already says +cov / +ew
    if spec == "rulix":                                   # uses the sensors, not the HI: no +cov / +ew suffix
        return "rulix"
    if spec.startswith("chronos:"):                      # chronos:amazon/chronos-2 -> chronos-2(+cov)
        s = spec.split("/")[-1] + ("+cov" if cov and "chronos-2" in spec else "")
        return s + (f"+ew{smooth}" if smooth and smooth > 1 else "")
    s = spec.replace("timestral:mistralai/", "").replace("timestral:", "").replace("/", "_")
    s += "+cov" if cov and spec.startswith("timestral") else ""
    return s + (f"+ew{smooth}" if smooth and smooth > 1 and spec != "hi-direct" else "")


def unit_grid(u, hi_vals, dt, regular):
    """Place one unit's readouts on the forecast grid: positions g (n,) and the HI series on the grid."""
    if regular:
        g = np.arange(len(u.idx))
    else:
        g = np.round((u.time - u.time[0]) / dt).astype(int)
        g = np.maximum.accumulate(g)
    series = np.full(g[-1] + 1, np.nan, np.float32)
    series[g] = hi_vals                                  # duplicates on one grid cell keep the last readout
    return g, series


def build_points(units, hi, dt, regular, min_ctx, max_ctx, stride, cov_idx):
    pts = []
    for u in units:
        h = hi.series(u.X)
        g, s = unit_grid(u, h, dt, regular)
        covs = None
        if cov_idx is not None:
            covs = np.full((len(cov_idx), len(s)), np.nan, np.float32)
            covs[:, g] = u.X[:, cov_idx].T
        for i in range(len(u.idx)):
            if i + 1 < min_ctx or (i % stride and i != len(u.idx) - 1):
                continue
            end = g[i] + 1
            beg = max(0, end - max_ctx)
            pts.append(dict(uid=u.uid, idx=int(u.idx[i]), time=float(u.time[i]), y=float(u.rul[i]),
                            y_raw=float(u.rul_raw[i]), hi_now=float(h[i]), to_failure=u.to_failure,
                            ctx=s[beg:end], cov=None if covs is None else covs[:, beg:end], X=u.X[i]))
    return pts


def _is_oom(e):
    return "out of memory" in str(e).lower() or type(e).__name__ == "OutOfMemoryError"


def _free_gpu():
    gc.collect()
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except Exception:  # noqa: BLE001
        pass


def mem_status():
    """'RAM x/y GB, GPU peak z GB' for the progress lines (to see which memory runs out)."""
    parts = []
    try:
        import psutil
        vm = psutil.virtual_memory()
        parts.append(f"RAM {(vm.total - vm.available) / 1e9:.1f}/{vm.total / 1e9:.1f} GB")
    except Exception:  # noqa: BLE001
        pass
    try:
        import torch
        if torch.cuda.is_available():
            parts.append(f"GPU peak {torch.cuda.max_memory_allocated() / 1e9:.1f} GB")
            torch.cuda.reset_peak_memory_stats()
    except Exception:  # noqa: BLE001
        pass
    return ", ".join(parts)


def forecast_safe(f, ctx, H, cov, log, state):
    """f.forecast in chunks of at most state['chunk'] rows. On a GPU out-of-memory error the chunk is halved and
    KEPT halved for the rest of the run, so the error is not provoked again batch after batch (results identical)."""
    while True:
        n = max(1, min(state["chunk"], len(ctx)))
        try:
            parts = [f.forecast(ctx[i:i + n], H, None if cov is None else cov[i:i + n]) for i in range(0, len(ctx), n)]
            return np.concatenate(parts)
        except Exception as e:  # noqa: BLE001
            if not _is_oom(e) or n == 1:
                raise
            msg = str(e).splitlines()[0][:120]
        _free_gpu()                               # outside the except block: its traceback (GPU tensors) is gone
        state["chunk"] = n // 2
        log(f"    [oom] {n} series at once do not fit in GPU memory; using {state['chunk']} from now on ({msg})")


def run_forecaster(f, pts, H, batch, log, to_cdf=None, ckpt=None, ckpt_every=120.0):
    """Forecast every point. With `to_cdf` each batch is reduced to its failure CDF at once (small to keep), and
    with `ckpt` the finished batches are saved every `ckpt_every` seconds, so an interrupted run resumes there."""
    order = np.argsort([len(p["ctx"]) for p in pts], kind="stable")
    out, done_mask = None, np.zeros(len(pts), bool)
    if ckpt and os.path.exists(ckpt):
        z = np.load(ckpt)
        if len(z["done"]) == len(pts):
            out, done_mask = z["out"].astype(np.float16), z["done"].astype(bool)
            log(f"    resuming: {int(done_mask.sum())}/{len(pts)} forecasts already saved in {ckpt}")
    t0, last_save, new = time.time(), time.time(), 0
    state = {"chunk": batch}
    starts = [s0 for s0 in range(0, len(order), batch) if not done_mask[order[s0:s0 + batch]].all()]
    for nb, start in enumerate(starts):
        ids = order[start:start + batch]
        T = max(len(pts[i]["ctx"]) for i in ids)
        ctx = np.full((len(ids), 1, T), np.nan, np.float32)
        cov = None
        if pts[ids[0]]["cov"] is not None:
            cov = np.full((len(ids), pts[ids[0]]["cov"].shape[0], T), np.nan, np.float32)
        for j, i in enumerate(ids):
            c = pts[i]["ctx"]
            ctx[j, 0, T - len(c):] = c
            if cov is not None:
                cov[j, :, T - len(c):] = pts[i]["cov"]
        q = forecast_safe(f, ctx, H, cov, log, state)
        r = to_cdf(q) if to_cdf is not None else q
        if out is None:
            out = np.zeros((len(pts),) + r.shape[1:], np.float16)   # CDFs / quantiles are stored in float16
        out[ids] = r
        done_mask[ids] = True
        new += len(ids)
        total = int(done_mask.sum())
        if ckpt and (time.time() - last_save > ckpt_every):
            tmp = ckpt + ".tmp.npz"
            np.savez(tmp, out=out, done=done_mask)
            os.replace(tmp, ckpt)
            last_save = time.time()
        if nb % 20 == 0 or total == len(pts):
            el = time.time() - t0
            log(f"    {total}/{len(pts)} forecasts, {el:.0f}s this session, ETA {el / new * (len(pts) - total):.0f}s"
                f" | {mem_status()}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--datasets", nargs="+", default=D.DATASETS)
    ap.add_argument("--models", nargs="+", default=["drift30", "hi-direct", "timestral:mistralai/Timestral-5M"])
    ap.add_argument("--splits", nargs="+", default=["val", "test"])
    ap.add_argument("--out", default="results/zero_shot")
    ap.add_argument("--covariates", action="store_true", help="feed the top-k HI features as past covariates")
    ap.add_argument("--n_cov", type=int, default=8)
    ap.add_argument("--min_ctx", type=int, default=8, help="first scored readout (readouts of context)")
    ap.add_argument("--max_ctx", type=int, default=2048, help="grid steps of context kept")
    ap.add_argument("--stride", type=int, default=1, help="score every k-th readout (1 = every readout)")
    ap.add_argument("--batch", type=int, default=256)
    ap.add_argument("--max_units", type=int, default=0, help="quick test: limit units per split")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--ckpt_every", type=float, default=60.0, help="seconds between in-run checkpoints")
    ap.add_argument("--smooth", type=int, default=0, help="causal EWMA span (readouts) applied to HI before forecasting")
    ap.add_argument("--n_units", type=int, default=0,
                    help="few-unit experiments: fit the health index on this many training units (0 = all)")
    ap.add_argument("--unit_seed", type=int, default=0, help="which random subset of training units (with --n_units)")
    ap.add_argument("--save_quantiles", action="store_true",
                    help="also store the HI quantile forecasts (needed by calibrate.py to re-choose the threshold)")
    a = ap.parse_args()
    check_args(a)

    os.makedirs(a.out, exist_ok=True)
    logf = open(os.path.join(a.out, "run.log"), "a", encoding="utf-8")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    log(f"== {time.strftime('%Y-%m-%d %H:%M:%S')} {' '.join(sys.argv)}")
    forecasters, failed = {}, []
    for name in a.datasets:
        ds = D.subset_train(D.load(name), a.n_units, a.unit_seed)
        hi = fit_health_index(ds, smooth=a.smooth)
        log(ds.summary())
        log(f"  health index: ridge alpha {hi.alpha:g}, val RMSE {hi.val_rmse:.3f}, failure threshold {hi.threshold:.3f}"
            + (f" (EWMA span {a.smooth}; unsmoothed {hi.threshold_raw:.3f})" if a.smooth > 1 else ""))
        H = int(32 * np.ceil((np.ceil(ds.cap / ds.dt) + 1) / 32))
        cov_idx = hi.top_features(min(a.n_cov, len(ds.features))) if a.covariates else None
        ddir = os.path.join(a.out, name)
        os.makedirs(ddir, exist_ok=True)
        json.dump({"threshold": hi.threshold, "threshold_raw": hi.threshold_raw, "smooth": a.smooth,
                   "alpha": hi.alpha, "val_rmse": hi.val_rmse, "cap": ds.cap,
                   "dt": ds.dt, "horizon": H, "features": list(map(str, ds.features)),
                   "cov_features": None if cov_idx is None else [str(ds.features[i]) for i in cov_idx]},
                  open(os.path.join(ddir, f"health_index{f'_ew{a.smooth}' if a.smooth > 1 else ''}.json"), "w"),
                  indent=1)
        K = int(np.ceil(ds.cap / ds.dt - 1e-9))
        rulix_model = None
        for split in a.splits:
            units = getattr(ds, split)
            if a.max_units:
                units = units[:a.max_units]
            pts = build_points(units, hi, ds.dt, ds.regular, a.min_ctx, a.max_ctx, a.stride,
                               cov_idx if a.covariates else None)
            log(f"  {split}: {len(units)} units, {len(pts)} scored readouts, horizon {H} steps")
            for spec in (m.replace("{dataset}", name) for m in a.models):   # {dataset}: per-data-set checkpoints
                if spec == "hi-direct" and a.smooth > 1:
                    continue                                # the regression ablation does not use the HI series
                path = os.path.join(ddir, f"{split}__{label(spec, a.covariates, a.smooth)}.npz")
                if os.path.exists(path) and not a.overwrite:
                    log(f"  [skip] {path} exists")
                    continue
                t0 = time.time()
                log(f"  {name} / {split} / {spec}")
                Qs, levels = None, None
                if spec == "hi-direct":
                    r = hi.direct_rul(np.stack([p["X"] for p in pts]))
                    F = (grid(ds.dt, ds.cap)[None, :] >= r[:, None] - 1e-9).astype(np.float32)
                elif spec == "rulix":
                    from tcl.rulix_baseline import fit_rulix, rulix_cdf
                    try:
                        if rulix_model is None:
                            rulix_model = fit_rulix(ds, hi, a.device)
                            log(f"    rulix: {len(rulix_model._fi)} sensors, {rulix_model.rul_per_step:g} RUL units "
                                f"per step, fleet lives {np.round(np.sort(rulix_model.lives), 1).tolist()[:20]}")
                        F = rulix_cdf(rulix_model, ds, units, pts)
                    except Exception as e:  # noqa: BLE001
                        log(f"  [error] rulix: {type(e).__name__}: {e}")
                        failed.append(f"{name}/{split}/{spec}")
                        continue
                else:
                    if spec not in forecasters:
                        try:
                            forecasters[spec] = load_forecaster(spec, a.device, a.covariates)
                        except Exception as e:  # noqa: BLE001
                            forecasters[spec] = e
                            log(f"  [error] cannot load {spec}: {type(e).__name__}: {e}")
                    if isinstance(forecasters[spec], Exception):
                        failed.append(f"{name}/{split}/{spec}")
                        continue
                    f = forecasters[spec]
                    if hasattr(f, "fit"):                   # classical model: fit on THIS data set's training units
                        from finetune import out_of_fold_series   # noqa: E402 (finetune imports this module)
                        tr = [unit_grid(u, h, ds.dt, ds.regular)[1]
                              for u, h in zip(ds.train, out_of_fold_series(ds, hi))]
                        f.fit(tr, window=K)
                        log(f"    {spec}: drift prior {f.m0:.5f} +- {f.s0:.5f} per step, diffusion {f.sig:.5f}")
                    ckpt = path[:-4] + ".partial.npz"
                    if a.save_quantiles:                    # keep the quantiles on the RUL grid, CDF afterwards
                        Qs = run_forecaster(f, pts, H, a.batch, log, to_cdf=lambda q: q[:, :K],
                                            ckpt=ckpt, ckpt_every=a.ckpt_every)
                        levels = np.asarray(f.levels, np.float32)
                        F = np.concatenate([failure_cdf(Qs[i:i + CHUNK].astype(np.float32), f.levels, hi.threshold,
                                                        ds.dt, ds.cap) for i in range(0, len(Qs), CHUNK)])
                    else:
                        F = run_forecaster(f, pts, H, a.batch, log,
                                           to_cdf=lambda q, f=f: failure_cdf(q, f.levels, hi.threshold, ds.dt, ds.cap),
                                           ckpt=ckpt, ckpt_every=a.ckpt_every)
                cols = {k: np.array([p[k] for p in pts]) for k in ("uid", "idx", "time", "y", "y_raw", "hi_now",
                                                                     "to_failure")}
                tmp = path[:-4] + ".tmp.npz"
                extra = {} if Qs is None else {"Q": Qs.astype(np.float16), "levels": levels,
                                               "threshold": np.float32(hi.threshold)}
                np.savez_compressed(tmp, F=F.astype(np.float16), dt=ds.dt, cap=ds.cap, **cols, **extra)
                os.replace(tmp, path)                       # a finished file is never half-written
                if os.path.exists(path[:-4] + ".partial.npz"):
                    os.remove(path[:-4] + ".partial.npz")
                log(f"  saved {path} ({time.time() - t0:.0f}s)")
                del F, Qs
                _free_gpu()
            del pts
            gc.collect()
        del ds, hi
        gc.collect()
    if failed:
        log(f"done with {len(failed)} skipped runs (model could not be loaded or failed): {', '.join(failed)}")
        sys.exit(1)
    log("done")


if __name__ == "__main__":
    main()
