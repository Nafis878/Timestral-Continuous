"""Health index (HI): a linear map from the normalised features to min(RUL, cap) / cap.

HI is about 1 while the unit is healthy and falls towards 0 at failure. It is fitted by ridge regression on
training units only, with the ridge strength chosen on validation units. The failure threshold is the mean
fitted HI of training readouts whose true RUL is at most `eps_frac * cap` (this removes the fit bias at the end
of life). A forecaster then extrapolates HI and the RUL distribution follows from first passage (tcl.rul).
"""

from dataclasses import dataclass

import numpy as np

ALPHAS = (0.1, 1.0, 10.0, 100.0, 1000.0)


def ewma(h, span):
    """Causal exponential moving average over a unit's readouts (span in readouts; 0 or 1 = no smoothing).
    Uses only past and current readouts, so it can be applied online."""
    h = np.asarray(h, np.float32)
    if not span or span <= 1 or len(h) == 0:
        return h
    a = 2.0 / (span + 1.0)
    out = np.empty_like(h)
    s = float(h[0])
    for i, v in enumerate(h):
        s = float(v) if i == 0 else a * float(v) + (1.0 - a) * s
        out[i] = s
    return out


@dataclass
class HealthIndex:
    w: np.ndarray
    b: float
    threshold: float
    alpha: float
    val_rmse: float
    cap: float
    smooth: int = 0                     # causal EWMA span applied to each unit's HI series before forecasting
    threshold_raw: float = None         # threshold of the unsmoothed HI (used by direct_rul)

    def __call__(self, X):
        return (np.asarray(X, np.float32) @ self.w + self.b).astype(np.float32)

    def series(self, X):
        """The HI series of one unit (rows of X in time order), smoothed causally if `smooth` > 1."""
        return ewma(self(X), self.smooth)

    def direct_rul(self, X):
        """HI read as a capped RUL without any forecasting (ablation: regression instead of extrapolation)."""
        thr = self.threshold if self.threshold_raw is None else self.threshold_raw
        span = 1.0 - thr
        return np.clip((self(X) - thr) / max(span, 1e-6), 0.0, 1.0) * self.cap

    def top_features(self, k):
        return np.argsort(-np.abs(self.w))[:k]


def _stack(units, cap):
    X = np.concatenate([u.X for u in units])
    y = np.concatenate([np.minimum(u.rul_raw, cap) / cap for u in units]).astype(np.float64)
    r = np.concatenate([u.rul_raw for u in units])
    return X.astype(np.float64), y, r


def fit_health_index(ds, eps_frac=0.05, smooth=0) -> HealthIndex:
    Xt, yt, rt = _stack(ds.train, ds.cap)
    Xv, yv, _ = _stack(ds.val, ds.cap)
    mu = Xt.mean(0)
    A = np.c_[Xt - mu, np.ones(len(Xt))]
    G, g = A.T @ A, A.T @ yt
    best = None
    for a in ALPHAS:
        reg = a * np.eye(A.shape[1])
        reg[-1, -1] = 0.0                                  # do not shrink the intercept
        coef = np.linalg.solve(G + reg, g)
        pv = (Xv - mu) @ coef[:-1] + coef[-1]
        rmse = float(np.sqrt(np.mean((pv - yv) ** 2)))
        if best is None or rmse < best[0]:
            best = (rmse, a, coef)
    rmse, a, coef = best
    w = coef[:-1].astype(np.float32)
    b = float(coef[-1] - mu @ coef[:-1])
    def end_threshold(hi_train):
        end = rt <= eps_frac * ds.cap
        return float(hi_train[end].mean()) if end.any() else float(np.quantile(hi_train, 0.01))

    thr_raw = end_threshold(Xt @ w + b)
    thr = thr_raw
    if smooth and smooth > 1:                              # threshold of the smoothed series (smoothing lags)
        thr = end_threshold(np.concatenate([ewma(u.X @ w + b, smooth) for u in ds.train]))
    return HealthIndex(w, b, thr, a, rmse, ds.cap, int(smooth or 0), thr_raw)
