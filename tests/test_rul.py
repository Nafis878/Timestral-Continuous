"""Unit tests of the first-passage RUL maths (numpy only; run: python -m pytest -q tests)."""

import numpy as np

from tcl.forecasters import LEVELS21
from tcl.rul import crps, exceed_prob, failure_cdf, risk_within, rul_mean, rul_quantile

L = np.array(LEVELS21)


def _det(path):
    """Degenerate quantile forecast: every quantile equals the path (N, H, Q)."""
    return np.repeat(np.asarray(path, float)[None, :, None], len(L), -1)


def test_deterministic_crossing():
    H, cap = 128, 125.0
    path = 1.0 - np.arange(1, H + 1) / 50.0             # crosses 0 at step 50
    F = failure_cdf(_det(path), L, 0.0, 1.0, cap)
    assert rul_quantile(F, 0.5, 1.0, cap)[0] == 50.0
    assert F[0, 48] == 0.0 and F[0, 49] == 1.0


def test_never_crossing_gives_cap():
    F = failure_cdf(_det(np.ones(128)), L, 0.0, 1.0, 125.0)
    assert rul_quantile(F, 0.5, 1.0, 125.0)[0] == 125.0
    assert abs(rul_mean(F, 1.0, 125.0)[0] - 125.0) < 1e-6


def test_exceed_prob_interpolates_levels():
    q = np.array([[np.linspace(-1, 1, len(L))]])          # (1, 1, Q) quantiles
    g = exceed_prob(q, L, 0.0)[0, 0]
    assert abs(g - 0.5) < 1e-9                             # threshold at the median quantile
    assert exceed_prob(q, L, -5.0)[0, 0] == 0.0 and exceed_prob(q, L, 5.0)[0, 0] == 1.0


def test_cdf_monotone_and_capped():
    rng = np.random.default_rng(0)
    q = np.sort(rng.normal(size=(7, 128, len(L))), -1)
    F = failure_cdf(q, L, 0.0, 1.0, 125.0)
    assert (np.diff(F, axis=1) >= -1e-7).all() and (F[:, -1] == 1.0).all()


def test_crps_of_point_mass_is_absolute_error():
    path = 1.0 - np.arange(1, 129) / 40.0                 # RUL 40
    F = failure_cdf(_det(path), L, 0.0, 1.0, 125.0)
    for y in (10.0, 40.0, 90.0):
        assert abs(crps(F, np.array([y]), 1.0, 125.0)[0] - abs(40.0 - y)) <= 1.0


def test_risk_within_lead():
    path = 1.0 - np.arange(1, 129) / 20.0                 # fails at step 20
    F = failure_cdf(_det(path), L, 0.0, 1.0, 125.0)
    assert risk_within(F, 30, 1.0, 125.0)[0] == 1.0 and risk_within(F, 10, 1.0, 125.0)[0] == 0.0


def test_irregular_grid_step():
    path = 1.0 - np.arange(1, 129) / 25.0                 # crosses at step 25 -> 50 time units with dt = 2
    F = failure_cdf(_det(path), L, 0.0, 2.0, 100.0)
    assert rul_quantile(F, 0.5, 2.0, 100.0)[0] == 50.0


def test_ewma_is_causal_and_smooth():
    from tcl.health import ewma
    h = np.array([1.0, 1.0, 0.0, 0.0, 0.0], np.float32)
    s = ewma(h, 3)
    assert s[0] == 1.0 and s[1] == 1.0                    # unaffected by later readouts
    assert 0.0 < s[2] < 1.0 and np.all(np.diff(s[1:]) <= 0)
    assert np.array_equal(ewma(h, 0), h)


def test_pit_recalibration_is_monotone_and_keeps_the_cap():
    import calibrate as C
    rng = np.random.default_rng(0)
    K, n = 50, 400
    g = np.arange(1, K + 1, dtype=float)
    y = rng.uniform(0, 40, n)
    F = np.clip((g[None, :] - y[:, None] + 15) / 10, 0, 1)   # a biased CDF: says failure ~15 steps too early
    F[:, -1] = 1.0
    d = {"y": y, "dt": 1.0, "cap": float(K)}
    R = C.fit_pit_map(F, d)
    Fn = C.apply_pit_map(F, R)
    assert np.all(np.diff(Fn, axis=1) >= -1e-7) and np.all(Fn[:, -1] == 1.0)
    assert C.mean_crps(Fn, d) < C.mean_crps(F, d)
