"""Validation-calibrated RUL distributions for supervised point predictors (the supervised analogue of @pit).

A point model gives one RUL per readout. Its validation residuals e = y - p, grouped by the level of the
prediction (quantile bins of p, so the spread may differ near failure and on the plateau), turn each test
prediction into a distribution: RUL = clip(p + e, 0, cap) with e drawn from the residuals of its bin. The result
is a failure CDF F on the same grid as the forecasting models (tcl.rul), so CRPS, coverage, risk alarms and
alarm rules are computed identically. Only validation units are used.
"""

import os

import numpy as np

from tcl.rul import grid


def bin_edges(p_val, n_bins=10, min_per_bin=200):
    n_bins = int(max(1, min(n_bins, len(p_val) // max(min_per_bin, 1))))
    e = np.unique(np.quantile(p_val, np.linspace(0, 1, n_bins + 1)[1:-1]))
    return e


def residual_cdf(p_val, y_val, p, dt, cap, n_bins=10, min_per_bin=200):
    """F (N, K): P(min(RUL, cap) <= g_k) for predictions p, from the validation residuals in p's bin."""
    p_val, y_val, p = (np.asarray(a, np.float64) for a in (p_val, y_val, p))
    p_val, p = np.clip(p_val, 0, cap), np.clip(p, 0, cap)
    edges = bin_edges(p_val, n_bins, min_per_bin)
    bv, bt = np.searchsorted(edges, p_val, side="right"), np.searchsorted(edges, p, side="right")
    g = grid(dt, cap)
    F = np.zeros((len(p), len(g)), np.float32)
    for b in np.unique(bt):
        e = np.sort(y_val[bv == b] - p_val[bv == b])
        if len(e) == 0:                                    # empty bin (cannot happen with quantile edges): all residuals
            e = np.sort(y_val - p_val)
        i = np.flatnonzero(bt == b)
        F[i] = np.searchsorted(e, g[None, :] - p[i, None], side="right") / len(e)
    F = np.maximum.accumulate(F, axis=1)
    F[:, -1] = 1.0
    return F


def val_path(test_path):
    """<root>/predictions/<data set>/<model>__s<seed>.npz -> <root>/predictions_val/<data set>/<same name>."""
    d, f = os.path.split(test_path)
    root, ds = os.path.split(d)
    base, pred = os.path.split(root)
    return os.path.join(base, pred + "_val", ds, f) if pred == "predictions" else None


def load_val(test_path):
    vp = val_path(test_path)
    if vp is None or not os.path.exists(vp):
        return None
    z = np.load(vp)
    return {k: z[k] for k in z.files}


def val_bundle(zv, dt, cap, n_bins=10):
    """The validation split as a results dict (in-sample distribution), e.g. to choose a risk-alarm p*."""
    y, p, u = zv["y"].astype(np.float64), zv["p"].astype(np.float64), zv["u"].astype(np.int64)
    F = residual_cdf(p, y, p, dt, cap, n_bins)
    t = zv["t"].astype(np.int64) if "t" in zv else np.zeros(len(y), np.int64)
    return {"F": F, "y": np.minimum(y, cap), "y_raw": y, "uid": u, "idx": t, "to_failure": np.ones(len(y), bool),
            "dt": float(dt), "cap": float(cap)}
