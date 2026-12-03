"""Point, consistency, probabilistic and decision metrics.

Skill@h, the threshold-alarm metrics (re-alarms, false alarms with margin m, stable-alarm lead, missed stable
alarms) and the hysteresis rule follow the definitions of the Continuous RUL Benchmark, so numbers are directly
comparable with the companion study. New here: risk-based alarms (alarm while P(RUL <= lead) >= p*) and a simple
maintenance cost per unit observed to failure.
"""

import numpy as np

THETAS = (20, 30, 50)
MARGIN = 10.0


def rmse(p, y):
    return float(np.sqrt(np.mean((np.asarray(p) - np.asarray(y)) ** 2)))


def by_unit(u):
    u = np.asarray(u)
    starts = np.flatnonzero(np.r_[True, u[1:] != u[:-1]])
    return [slice(a, b) for a, b in zip(starts, np.r_[starts[1:], len(u)])]


def skill_h(p, y, u, idx, h, cap=None):
    """1 - TCE_h / TCE_h(constant) over pairs of readouts h apart in the same unit; below-cap if cap is given."""
    num, den = [], []
    key = {}
    for i, (uu, c) in enumerate(zip(u, idx)):
        key[(int(uu), int(c))] = i
    for (uu, c), i in key.items():
        j = key.get((uu, c + h))
        if j is None:
            continue
        if cap is not None and (y[i] >= cap or y[j] >= cap):
            continue
        num.append(abs((p[j] - p[i]) - (y[j] - y[i])))
        den.append(abs(y[j] - y[i]))
    if not den or np.mean(den) == 0:
        return float("nan")
    return float(1.0 - np.mean(num) / np.mean(den))


def alarm_states(score, theta, hysteresis=False, above=False):
    """Alarm on while score < theta (point RUL) or score >= theta (risk, above=True).
    Hysteresis (point RUL only): clear only after 3 consecutive readouts above theta + 5."""
    s = np.asarray(score, float)
    on = s >= theta if above else s < theta
    if not hysteresis:
        return on
    out = np.zeros(len(s), bool)
    state, run = False, 0
    for k, v in enumerate(s):
        if v < theta:
            state, run = True, 0
        elif state:
            run = run + 1 if v > theta + 5 else 0
            if run >= 3:
                state, run = False, 0
        out[k] = state
    return out


def debounce(on, off, k_on=1, k_off=3):
    """Latched alarm: switches on after `k_on` consecutive readouts with `on`, and off again only after `k_off`
    consecutive readouts with `off` (`off` should imply not `on`). k_on=1, k_off=3 with on = RUL < theta and
    off = RUL > theta + 5 is the benchmark's hysteresis rule."""
    on, off = np.asarray(on, bool), np.asarray(off, bool)
    out = np.zeros(len(on), bool)
    state, run_on, run_off = False, 0, 0
    for k in range(len(on)):
        run_on = run_on + 1 if on[k] else 0
        run_off = run_off + 1 if off[k] else 0
        if not state and run_on >= k_on:
            state, run_off = True, 0
        elif state and run_off >= k_off:
            state, run_on = False, 0
        out[k] = state
    return out


def unit_alarm_metrics(y, a, theta):
    ev = np.flatnonzero(a & np.r_[True, ~a[:-1]])
    r = {"realarms": max(len(ev) - 1, 0), "false_alarms": int(np.sum(y[ev] > theta + MARGIN)),
         "eligible": bool(y[-1] < theta), "lead": np.nan, "missed": np.nan}
    if r["eligible"]:
        if a[-1]:
            k = len(a) - 1
            while k > 0 and a[k - 1]:
                k -= 1
            r["lead"], r["missed"] = float(y[k]), 0.0
        else:
            r["missed"] = 1.0
    return r


def alarm_summary(y, u, states_fn, theta):
    rec = [unit_alarm_metrics(np.asarray(y)[s], states_fn(s), theta) for s in by_unit(u)]
    out = {}
    for k in ("realarms", "false_alarms", "lead", "missed"):
        v = np.array([r[k] for r in rec], float)
        out[k] = float(np.nanmean(v)) if np.isfinite(v).any() else float("nan")
    out["n_eligible"] = int(sum(r["eligible"] for r in rec))
    return out


def unit_cost(y_raw, a, cap, ratio):
    """Act (inspect / repair) at the first alarm. Preventive action costs 1 plus the wasted share of life
    (true RUL at the action / cap); no alarm before failure costs `ratio` (unplanned failure)."""
    first = np.flatnonzero(a)
    if len(first) == 0:
        return float(ratio), 0.0, 1.0
    wasted = min(float(y_raw[first[0]]), cap) / cap
    return 1.0 + wasted, wasted, 0.0


def cost_summary(y_raw, u, to_failure, states_fn, cap, ratio):
    rows = [unit_cost(np.asarray(y_raw)[s], states_fn(s), cap, ratio)
            for s, tf in zip(by_unit(u), to_failure) if tf]
    if not rows:
        return {"cost": float("nan"), "wasted": float("nan"), "unplanned": float("nan"), "n_units": 0}
    c, w, f = np.array(rows).T
    return {"cost": float(c.mean()), "wasted": float(w.mean()), "unplanned": float(f.mean()), "n_units": len(rows)}


def life_stage(y, cap):
    """0 healthy (on the plateau), 1 degrading, 2 critical (true RUL <= 30)."""
    y = np.asarray(y)
    return np.where(y >= cap, 0, np.where(y > 30, 1, 2))
