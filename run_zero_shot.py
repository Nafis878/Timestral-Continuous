"""Stage 1: zero-shot RUL distributions from health-index forecasts, scored at every readout.

For every data set: fit the health index (HI) on training units, then for every readout of every validation and
test unit forecast HI over the horizon and turn the quantile forecast into a failure CDF by first passage
(tcl.rul). Results go to <out>/<dataset>/<split>__<model>.npz (resumable: existing files are skipped).

  python run_zero_shot.py --datasets CMAPSS-FD001 PHM08 SCANIA \
      --models drift30 hi-direct timestral:mistralai/Timestral-5M timestral:mistralai/Timestral-209M \
      --out results/zero_shot

Models: timestral:<hub repo> (add --covariates to also feed the top sensors as past covariates), drift<W>,
naive, and hi-direct (the HI read as RUL without forecasting: the regression ablation).
"""

import argparse
import json
import os
import sys
import time

import numpy as np

from tcl import data as D
from tcl.forecasters import load_forecaster
from tcl.health import fit_health_index
from tcl.rul import failure_cdf, grid


def label(spec, cov):
    s = spec.replace("timestral:mistralai/", "").replace("timestral:", "").replace("/", "_")
    return s + ("+cov" if cov and spec.startswith("timestral") else "")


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
        h = hi(u.X)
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


def run_forecaster(f, pts, H, batch, log):
    order = np.argsort([len(p["ctx"]) for p in pts], kind="stable")
    out = [None] * len(pts)
    t0, done = time.time(), 0
    for start in range(0, len(order), batch):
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
        q = f.forecast(ctx, H, cov)
        for j, i in enumerate(ids):
            out[i] = q[j]
        done += len(ids)
        if (start // batch) % 20 == 0 or done == len(pts):
            el = time.time() - t0
            log(f"    {done}/{len(pts)} forecasts, {el:.0f}s elapsed, ETA {el / done * (len(pts) - done):.0f}s")
    return np.stack(out)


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
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    logf = open(os.path.join(a.out, "run.log"), "a", encoding="utf-8")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")
        logf.flush()

    log(f"== {time.strftime('%Y-%m-%d %H:%M:%S')} {' '.join(sys.argv)}")
    forecasters = {}
    for name in a.datasets:
        ds = D.load(name)
        hi = fit_health_index(ds)
        log(ds.summary())
        log(f"  health index: ridge alpha {hi.alpha:g}, val RMSE {hi.val_rmse:.3f}, failure threshold {hi.threshold:.3f}")
        H = int(32 * np.ceil((np.ceil(ds.cap / ds.dt) + 1) / 32))
        cov_idx = hi.top_features(min(a.n_cov, len(ds.features))) if a.covariates else None
        ddir = os.path.join(a.out, name)
        os.makedirs(ddir, exist_ok=True)
        json.dump({"threshold": hi.threshold, "alpha": hi.alpha, "val_rmse": hi.val_rmse, "cap": ds.cap,
                   "dt": ds.dt, "horizon": H, "features": list(map(str, ds.features)),
                   "cov_features": None if cov_idx is None else [str(ds.features[i]) for i in cov_idx]},
                  open(os.path.join(ddir, "health_index.json"), "w"), indent=1)
        for split in a.splits:
            units = getattr(ds, split)
            if a.max_units:
                units = units[:a.max_units]
            pts = build_points(units, hi, ds.dt, ds.regular, a.min_ctx, a.max_ctx, a.stride,
                               cov_idx if a.covariates else None)
            log(f"  {split}: {len(units)} units, {len(pts)} scored readouts, horizon {H} steps")
            for spec in a.models:
                path = os.path.join(ddir, f"{split}__{label(spec, a.covariates)}.npz")
                if os.path.exists(path) and not a.overwrite:
                    log(f"  [skip] {path} exists")
                    continue
                t0 = time.time()
                log(f"  {name} / {split} / {spec}")
                if spec == "hi-direct":
                    r = hi.direct_rul(np.stack([p["X"] for p in pts]))
                    F = (grid(ds.dt, ds.cap)[None, :] >= r[:, None] - 1e-9).astype(np.float32)
                else:
                    if spec not in forecasters:
                        forecasters[spec] = load_forecaster(spec, a.device, a.covariates)
                    f = forecasters[spec]
                    q = run_forecaster(f, pts, H, a.batch, log)
                    F = failure_cdf(q, f.levels, hi.threshold, ds.dt, ds.cap)
                cols = {k: np.array([p[k] for p in pts]) for k in ("uid", "idx", "time", "y", "y_raw", "hi_now",
                                                                     "to_failure")}
                np.savez_compressed(path, F=F.astype(np.float16), dt=ds.dt, cap=ds.cap, **cols)
                log(f"  saved {path} ({time.time() - t0:.0f}s)")
    log("done")


if __name__ == "__main__":
    main()
