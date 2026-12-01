"""RUL distribution from quantile forecasts of a health index, by first passage.

For a forecast of HI over steps k = 1..H (step = dt time units) with quantiles q[k, j] at levels p_j:

    G(k) = P(HI_{t+k} <= thr)           read from the quantiles by linear interpolation in the level
    F(k) = max_{j <= k} G(j)            failure CDF of the RUL, P(RUL <= k * dt)

If the HI paths decrease monotonically, F is exactly the first-passage CDF, because a path that is below the
threshold at step k has crossed it at some step <= k. Otherwise F is a lower bound of the first-passage CDF
(a path may cross and come back). Only per-step (marginal) quantiles are needed, no joint sample paths.

The RUL is capped like the labels: P(min(RUL, cap) <= cap) = 1, so F is set to 1 from the step that reaches
the cap. All functions are vectorised over a leading batch axis.
"""

import numpy as np


def exceed_prob(q, levels, thr):
    """G = P(X <= thr) per (batch, step) from sorted quantiles q (N, H, Q); 0 below the lowest, 1 above."""
    q = np.asarray(q, np.float64)
    L = np.asarray(levels, np.float64)
    below = (q <= thr).sum(-1)                              # number of quantiles at or below thr
    Q = q.shape[-1]
    lo = np.clip(below - 1, 0, Q - 1)
    hi = np.clip(below, 0, Q - 1)
    qlo = np.take_along_axis(q, lo[..., None], -1)[..., 0]
    qhi = np.take_along_axis(q, hi[..., None], -1)[..., 0]
    frac = np.clip((thr - qlo) / np.maximum(qhi - qlo, 1e-12), 0.0, 1.0)
    g = L[lo] + frac * (L[hi] - L[lo])
    g = np.where(below == 0, 0.0, g)
    g = np.where(below == Q, 1.0, g)
    return g


def failure_cdf(q, levels, thr, dt, cap):
    """F (N, K) on the grid k * dt, k = 1..K with K = ceil(cap / dt); F[:, K-1] = 1 (capped RUL)."""
    K = int(np.ceil(cap / dt - 1e-9))
    H = q.shape[1]
    if H < K:
        raise ValueError(f"horizon {H} steps is shorter than the cap ({K} steps); increase --horizon")
    G = exceed_prob(q[:, :K], levels, thr)
    F = np.maximum.accumulate(G, axis=1)
    F[:, -1] = 1.0
    return F.astype(np.float32)


def grid(dt, cap):
    K = int(np.ceil(cap / dt - 1e-9))
    return np.minimum(np.arange(1, K + 1) * dt, cap)


def rul_quantile(F, p, dt, cap):
    """Smallest grid value x with F(x) >= p."""
    g = grid(dt, cap)
    k = np.argmax(F >= p, axis=1)
    return g[k]


def rul_mean(F, dt, cap):
    """E[min(RUL, cap)] = integral of the survival 1 - F over [0, cap] (step function on the grid)."""
    g = grid(dt, cap)
    widths = np.diff(np.r_[0.0, g])
    surv = np.c_[np.ones(len(F)), 1.0 - F[:, :-1]]          # survival on [x_{k-1}, x_k)
    return (surv * widths).sum(1)


def crps(F, y, dt, cap):
    """CRPS of the capped RUL distribution against capped truths y (N,), integrating on the grid."""
    g = grid(dt, cap)
    widths = np.diff(np.r_[0.0, g])
    Fl = np.c_[np.zeros(len(F)), F[:, :-1]]                  # F on [x_{k-1}, x_k)
    left = np.r_[0.0, g[:-1]]
    ind = (left[None, :] >= np.asarray(y)[:, None]).astype(np.float64)
    return ((Fl - ind) ** 2 * widths).sum(1)


def pit(F, y, dt, cap):
    """Probability integral transform F(y) for calibration plots (interpolated on the grid)."""
    g = np.r_[0.0, grid(dt, cap)]
    Fg = np.c_[np.zeros(len(F)), F]
    return np.array([np.interp(v, g, f) for v, f in zip(np.asarray(y), Fg)])


def risk_within(F, lead, dt, cap):
    """P(RUL <= lead) for each row: the probability of failing before the next maintenance opportunity."""
    g = grid(dt, cap)
    k = int(np.searchsorted(g, min(lead, cap) - 1e-9))
    return F[:, min(k, F.shape[1] - 1)]
