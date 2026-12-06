"""RULix (Saretzky et al., arXiv 2611.36076; github.com/FelixSaretzky/RULix, Apache-2.0) as a baseline.

RULix is a foundation model for zero-shot RUL: an xLSTM pretrained on synthetic degradation SDEs. Its fit() trains
nothing; it calibrates the channel scaling, the time per step and the fleet lives from the run-to-failure training
units. Here it gets exactly the training units the other models see (the N-unit subset) and the raw sensor
features (all of them when they fit the model's 30 input slots, otherwise the 30 with the largest HI weights).

RULix itself returns only the median and q10/q90 per readout. For CRPS and alarms we need the whole distribution, so
this module uses the package's own steps (run_model, then its _first_passage: SDE simulation plus fleet lives for
the paths read as healthy) and keeps the simulated first-passage times (256 paths per readout, the paper's setting).
Their empirical CDF on our grid k*dt (capped at `cap`, like every other model) is the RUL distribution. The
simulation horizon is cut just above the cap: paths beyond it count as RUL >= cap, which is all a capped CDF needs
(the random draws up to the cut are the same as in an uncut run, so the capped CDF is unchanged).

Install on Kaggle/Colab (no other package is changed):
  pip install --no-deps xlstm==2.0.5 "rulix @ git+https://github.com/FelixSaretzky/RULix@09bbd771a35514c11f956f82d44231d393d04922"
"""

import numpy as np

from tcl.rul import grid

MAX_FEATURES = 30          # 32 input slots minus 2 operating-load slots


def rulix_features(ds, hi):
    n = len(ds.features)
    return np.arange(n) if n <= MAX_FEATURES else np.sort(hi.top_features(MAX_FEATURES))


def fit_rulix(ds, hi, device="cuda", paths=256, seed=0):
    from rulix import RULix

    fi = rulix_features(ds, hi)
    tr = [u for u in ds.train if u.to_failure]
    m = RULix(paths=paths, seed=seed, device=device).fit([u.X[:, fi] for u in tr], [u.rul_raw for u in tr])
    m._fi = fi
    m.sim_horizon = min(m.sim_horizon, int(np.ceil(ds.cap / m.rul_per_step)) + 2)
    return m


def rulix_cdf(m, ds, units, pts):
    """F (len(pts), K) on grid(dt, cap) for the scored readouts `pts` (built from `units` by build_points)."""
    from rulix.simulate import run_model

    g = grid(ds.dt, ds.cap)
    F = np.zeros((len(pts), len(g)), np.float32)
    where = {}
    for j, p in enumerate(pts):
        where.setdefault(p["uid"], []).append((j, p["idx"]))
    for u in units:
        if u.uid not in where:
            continue
        x = ((u.X[:, m._fi] - m.mean) / m.std * m.g).astype(np.float32)
        r = run_model(m._model, [x], m.device)
        th = m._first_passage(r, np.arange(len(x))) * m.rul_per_step          # (readouts, paths), RUL units
        rows, idx = map(np.array, zip(*where[u.uid]))
        pos = np.searchsorted(u.idx, idx)
        F[rows] = (th[pos][:, :, None] <= g[None, None, :] + 1e-9).mean(1)
    F[:, -1] = 1.0
    return F
