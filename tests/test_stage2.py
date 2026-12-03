import numpy as np

from tcl import metrics as M
from tcl import supervised as S
from tcl.data import Dataset, Unit, subset_train
from tcl.rul import crps, rul_quantile


def test_debounce_reproduces_hysteresis_and_delays_onset():
    rng = np.random.default_rng(0)
    for _ in range(300):
        s = np.cumsum(rng.normal(0, 8, rng.integers(1, 60))) + 30
        assert (M.alarm_states(s, 30, True) == M.debounce(s < 30, s > 35, 1, 3)).all()
    s = np.array([40, 20, 40, 20, 20, 20, 40, 40, 40, 40], float)
    a = M.debounce(s < 30, s > 35, 3, 3)
    assert a.tolist() == [False, False, False, False, False, True, True, True, False, False]


def test_residual_cdf_is_a_valid_cdf_and_centres_on_the_residuals():
    rng = np.random.default_rng(1)
    p_val = rng.uniform(0, 125, 4000)
    y_val = np.clip(p_val + rng.normal(5, 3, len(p_val)), 0, 125)   # model under-predicts by about 5
    p = np.array([20.0, 60.0, 100.0])
    F = S.residual_cdf(p_val, y_val, p, 1.0, 125.0)
    assert F.shape == (3, 125) and (np.diff(F, axis=1) >= 0).all() and (F[:, -1] == 1).all()
    med = rul_quantile(F, 0.5, 1.0, 125.0)
    assert np.all(np.abs(med - (p + 5)) <= 2)                         # median corrected by the residual bias
    assert crps(F, p + 5, 1.0, 125.0).mean() < np.abs(p - (p + 5)).mean()   # better than the raw point


def test_val_path_maps_predictions_to_predictions_val():
    assert S.val_path("/r/predictions/FD001/DAST__s42.npz").replace("\\", "/") == "/r/predictions_val/FD001/DAST__s42.npz"
    assert S.val_path("/r/other/FD001/DAST__s42.npz") is None


def test_subset_train_is_reproducible_and_keeps_val_test():
    mk = lambda i: Unit(i, np.arange(3), np.arange(3.0), np.zeros((3, 2), np.float32), np.ones(3), np.ones(3), True)  # noqa: E731
    ds = Dataset("x", 125.0, 1.0, True, ["a", "b"], [mk(i) for i in range(20)], [mk(100)], [mk(200)])
    a, b = subset_train(ds, 5, 0), subset_train(ds, 5, 0)
    assert [u.uid for u in a.train] == [u.uid for u in b.train] and len(a.train) == 5
    assert a.val == ds.val and a.test == ds.test
    assert subset_train(ds, 0, 0) is ds and subset_train(ds, 50, 0) is ds
