"""End-to-end smoke test on a synthetic fleet (no download). Run before the real experiments:

  python smoke_test.py                      # statistical forecasters only (CPU, seconds)
  python smoke_test.py --timestral          # also Timestral-5M on the GPU (or CPU) on 3 units

Checks: data containers, health-index fit, regular and irregular grids, first passage, all metrics.
"""

import argparse
import sys

import numpy as np

from tcl import metrics as M
from tcl.data import Dataset, Unit
from tcl.forecasters import load_forecaster
from tcl.health import fit_health_index
from tcl.rul import failure_cdf, rul_quantile
from run_zero_shot import build_points, run_forecaster


def fleet(n, regular, rng, cap):
    units = []
    for k in range(n):
        life = int(rng.integers(120, 260))
        if regular:
            time = np.arange(life, dtype=float)
        else:
            time = np.cumsum(rng.uniform(0.5, 6.0, size=life // 3))
            time = time[time < life]
        rul_raw = life - time
        health = np.minimum(1.0, rul_raw / cap)
        X = np.stack([health + 0.05 * rng.standard_normal(len(time)) for _ in range(4)]
                     + [rng.standard_normal(len(time))], 1).astype(np.float32)
        units.append(Unit(k, np.arange(len(time)), time, X, np.minimum(rul_raw, cap).astype(np.float32),
                          rul_raw.astype(np.float32), True))
    return units


def check(ds, specs, device, batch):
    hi = fit_health_index(ds)
    print(ds.summary(), f"| HI alpha {hi.alpha:g}, val RMSE {hi.val_rmse:.3f}, thr {hi.threshold:.3f}")
    H = int(32 * np.ceil((np.ceil(ds.cap / ds.dt) + 1) / 32))
    pts = build_points(ds.test, hi, ds.dt, ds.regular, 8, 2048, 1, hi.top_features(3))
    y = np.array([p["y"] for p in pts])
    u = np.array([p["uid"] for p in pts])
    idx = np.array([p["idx"] for p in pts])
    for spec in specs:
        f = load_forecaster(spec, device, use_covariates=True)
        q = run_forecaster(f, pts, H, batch, lambda m: None)
        assert q.shape == (len(pts), H, len(f.levels)), q.shape
        assert np.isfinite(q).all()
        F = failure_cdf(q, f.levels, hi.threshold, ds.dt, ds.cap)
        med = rul_quantile(F, 0.5, ds.dt, ds.cap)
        a = M.alarm_summary(y, u, lambda s: M.alarm_states(med[s], 30), 30)
        print(f"  {f.name:40s} RMSE {M.rmse(med, y):6.2f}  Skill@1 {M.skill_h(med, y, u, idx, 1):+.3f}  "
              f"missed@30 {a['missed']:.2f}  re-alarms {a['realarms']:.2f}")
        assert M.rmse(med, y) < ds.cap, "RMSE above the cap: something is wrong"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timestral", action="store_true")
    ap.add_argument("--repo", default="mistralai/Timestral-5M")
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    specs = ["naive", "drift30"]
    if a.timestral:
        import torch
        dev = a.device if (a.device != "cuda" or torch.cuda.is_available()) else "cpu"
        if dev != a.device:
            print("[note] no GPU visible: Timestral smoke test on CPU")
        a.device = dev
        specs.append(f"timestral:{a.repo}")
    for regular, cap, dt in ((True, 125.0, 1.0), (False, 100.0, 1.0)):
        ds = Dataset("synthetic-" + ("cycles" if regular else "irregular"), cap, dt, regular,
                     ["f0", "f1", "f2", "f3", "noise"])
        ds.train, ds.val, ds.test = fleet(30, regular, rng, cap), fleet(6, regular, rng, cap), fleet(3, regular, rng, cap)
        check(ds, specs, a.device, 64)
    print("SMOKE TEST PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
