"""Alarm rules that cut false alarms, chosen on validation units only (CPU; reads the stored RUL distributions).

Every rule acts per unit, readout by readout, and is scored with the benchmark's alarm metrics at theta = 30
(false alarm: an alarm that starts while the true RUL > 40; missed: no alarm at the end of a unit that reached
RUL < 30). Rules:

  median        alarm while the median RUL < 30                                  (benchmark "plain")
  median+hyst   on when median < 30, off after 3 readouts with median > 35        (benchmark "hysteresis")
  median+k3     like median+hyst, but on only after 3 consecutive readouts with median < 30
  risk*         on after k consecutive readouts with P(RUL <= 30) >= p_on, off after 3 readouts with risk < p_on / 2;
                (p_on, k) chosen on the validation units to minimise  false alarms + 0.1 re-alarms + W * late
                (late: 1 for a missed unit, (20 - lead) / 20 for an alarm raised less than 20 before failure)
  quantile*     same with the q-quantile of the RUL (q, k) instead of the risk

The supervised models of the benchmark get the fixed rules (median, median+hyst, median+k3) on the same test
readouts. Where their validation predictions exist (crb_rerun.py), `<model>@resid` also gets the tuned rules, on
its validation-residual distribution (tcl/supervised.py), tuned on its own validation windows.

  python alarm_policy.py --results RES --out RES/alarms --crb_dirs artifacts/crb_predictions
"""

import argparse
import glob
import json
import os
import warnings

import numpy as np
import pandas as pd

import analyze as A
from tcl import metrics as M
from tcl import supervised as S
from tcl.rul import risk_within, rul_quantile
from tcl.cli import check_args

THETA = 30
P_ON = np.round(np.arange(0.10, 0.96, 0.05), 2)
QS = (0.3, 0.4, 0.5, 0.6, 0.7)
KS = (1, 2, 3, 5)


LEAD_TARGET = 20.0          # an alarm raised later than this (true RUL at onset) counts as partly missed


def alarm_stats(y, u, states_fn, miss_weight):
    """Benchmark alarm metrics plus the tuning objective. `late` is the mean shortfall of the stable-alarm lead
    below LEAD_TARGET over eligible units (1 for a missed unit), which keeps the tuned rule away from alarms that
    only just catch the failure: those turn into misses on new units."""
    y = np.asarray(y)
    rec = [M.unit_alarm_metrics(y[s], states_fn(s), THETA) for s in M.by_unit(u)]
    mean = lambda k: float(np.nanmean([r[k] for r in rec])) if any(np.isfinite(r[k]) for r in rec) else float("nan")  # noqa: E731
    fa, re, mi, lead = mean("false_alarms"), mean("realarms"), mean("missed"), mean("lead")
    el = [r for r in rec if r["eligible"]]
    late = float(np.mean([1.0 if r["missed"] == 1.0 else max(0.0, LEAD_TARGET - r["lead"]) / LEAD_TARGET
                          for r in el])) if el else 0.0
    nz = lambda v: v if np.isfinite(v) else 0.0  # noqa: E731
    j = nz(fa) + 0.1 * nz(re) + miss_weight * late
    return {"realarms": re, "false_alarms": fa, "lead": lead, "missed": mi, "late": late, "objective": j}


def fixed_rules(med):
    return {
        "median": lambda s: med[s] < THETA,
        "median+hyst": lambda s: M.debounce(med[s] < THETA, med[s] > THETA + 5, 1, 3),
        "median+k3": lambda s: M.debounce(med[s] < THETA, med[s] > THETA + 5, 3, 3),
    }


def risk_rule(risk, p_on, k):
    return lambda s: M.debounce(risk[s] >= p_on, risk[s] < p_on / 2, k, 3)


def quantile_rule(rq, k):
    return lambda s: M.debounce(rq[s] < THETA, rq[s] > THETA + 5, k, 3)


def tune(dval, miss_weight):
    """(rule name, params, val objective) of the best risk and quantile rules on the validation units."""
    y, u, F, dt, cap = dval["y"], dval["uid"], dval["F"], dval["dt"], dval["cap"]
    risk = risk_within(F, THETA, dt, cap)
    best = {}
    for p in P_ON:
        for k in KS:
            j = alarm_stats(y, u, risk_rule(risk, p, k), miss_weight)["objective"]
            if "risk*" not in best or j < best["risk*"][1] - 1e-12:
                best["risk*"] = ({"p_on": float(p), "k": k}, j)
    for q in QS:
        rq = rul_quantile(F, q, dt, cap)
        for k in KS:
            j = alarm_stats(y, u, quantile_rule(rq, k), miss_weight)["objective"]
            if "quantile*" not in best or j < best["quantile*"][1] - 1e-12:
                best["quantile*"] = ({"q": q, "k": k}, j)
    return best


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--models", nargs="*", default=None, help="model labels (default: every model with val + test)")
    ap.add_argument("--crb_dirs", nargs="*", default=[])
    ap.add_argument("--crb_models", nargs="*", default=["Ridge", "HistGB", "LSTM", "TCN", "Transformer", "DAST",
                                                       "TSMixer", "CATT+TCT"])
    ap.add_argument("--miss_weight", type=float, default=10.0, help="a missed failure counts as this many false alarms")
    a = ap.parse_args()
    check_args(a, results=a.results)
    os.makedirs(a.out, exist_ok=True)
    rows, chosen = [], {}
    for ddir in sorted(glob.glob(os.path.join(a.results, "*"))):
        name = os.path.basename(ddir)
        tests = sorted(f for f in glob.glob(os.path.join(ddir, "test__*.npz")) if not f.endswith((".partial.npz", ".tmp.npz")))
        if not tests:
            continue
        ref = A.load(tests[0])
        runs = A.crb_runs(a.crb_dirs, A.CRB_NAME[name]) if a.crb_dirs and name in A.CRB_NAME else {}
        files = [f for m in a.crb_models for f in runs.get(m, [])]
        mask = A.common_mask(ref, files) if files else np.ones(len(ref["y"]), bool)
        print(f"{name}: scoring on {int(mask.sum())} of {len(mask)} test readouts", flush=True)
        for tp in tests:
            model = os.path.basename(tp)[len("test__"):-4]
            if a.models and model not in a.models:
                continue
            vp = os.path.join(ddir, f"val__{model}.npz")
            dt_ = A.subset(A.load(tp), mask)
            y, u = dt_["y"], dt_["uid"]
            med = rul_quantile(dt_["F"], 0.5, dt_["dt"], dt_["cap"])
            for rule, fn in fixed_rules(med).items():
                rows.append({"dataset": name, "model": model, "family": "zero-shot", "rule": rule, "params": "",
                             **alarm_stats(y, u, fn, a.miss_weight)})
            if not os.path.exists(vp) or model == "hi-direct":
                continue
            best = tune(A.load(vp), a.miss_weight)
            chosen.setdefault(name, {})[model] = {k: {"params": v[0], "val_objective": v[1]} for k, v in best.items()}
            risk = risk_within(dt_["F"], THETA, dt_["dt"], dt_["cap"])
            p, _ = best["risk*"]
            rows.append({"dataset": name, "model": model, "family": "zero-shot", "rule": "risk*",
                         "params": json.dumps(p), **alarm_stats(y, u, risk_rule(risk, p["p_on"], p["k"]), a.miss_weight)})
            p, _ = best["quantile*"]
            rq = rul_quantile(dt_["F"], p["q"], dt_["dt"], dt_["cap"])
            rows.append({"dataset": name, "model": model, "family": "zero-shot", "rule": "quantile*",
                         "params": json.dumps(p), **alarm_stats(y, u, quantile_rule(rq, p["k"]), a.miss_weight)})
        refm = A.subset(ref, mask)
        for m in a.crb_models:
            per_seed, per_seed_cal = [], []
            for f in runs.get(m, []):
                pred, agree = A.match_crb(refm, f)
                if agree < 0.99:
                    print(f"[warn] {name} {os.path.basename(f)}: labels agree on {agree:.1%} only; skipped")
                    continue
                med = np.clip(pred, 0, refm["cap"])
                per_seed.append({rule: alarm_stats(refm["y"], refm["uid"], fn, a.miss_weight)
                                 for rule, fn in fixed_rules(med).items()})
                zv = S.load_val(f)                         # validation predictions (crb_rerun.py): tuned rules too
                if zv is not None:
                    dval = S.val_bundle(zv, refm["dt"], refm["cap"])
                    F = S.residual_cdf(zv["p"], zv["y"], pred, refm["dt"], refm["cap"])
                    best = tune(dval, a.miss_weight)
                    risk = risk_within(F, THETA, refm["dt"], refm["cap"])
                    pr, pq = best["risk*"][0], best["quantile*"][0]
                    rq = rul_quantile(F, pq["q"], refm["dt"], refm["cap"])
                    per_seed_cal.append({
                        "risk*": alarm_stats(refm["y"], refm["uid"], risk_rule(risk, pr["p_on"], pr["k"]), a.miss_weight),
                        "quantile*": alarm_stats(refm["y"], refm["uid"], quantile_rule(rq, pq["k"]), a.miss_weight)})
            for tag, ps, fam, rules in ((m, per_seed, "supervised", ("median", "median+hyst", "median+k3")),
                                        (f"{m}@resid", per_seed_cal, "supervised, val-calibrated",
                                         ("risk*", "quantile*"))):
                for rule in rules:
                    if ps:
                        rows.append({"dataset": name, "model": tag, "family": f"{fam} ({len(ps)} seeds)",
                                     "rule": rule, "params": "per seed",
                                     **{k: float(np.nanmean([s[rule][k] for s in ps])) for k in ps[0][rule]}})
    df = pd.DataFrame(rows)
    if df.empty:
        raise SystemExit(f"no test__*.npz results found under {a.results}/<data set>/ (run Stage 1c first)")
    df.to_csv(os.path.join(a.out, "alarm_policies.csv"), index=False)
    json.dump(chosen, open(os.path.join(a.out, "alarm_policies_chosen.json"), "w"), indent=1)
    with open(os.path.join(a.out, "ALARMS.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# Alarm rules (theta = {THETA}; objective = false alarms + 0.1 re-alarms + {a.miss_weight:g} x late)\n\n")
        for name, g in df.groupby("dataset"):
            fh.write(f"## {name}\n\n")
            t = g.sort_values("objective")[["model", "family", "rule", "params", "false_alarms", "missed", "late",
                                            "realarms", "lead", "objective"]]
            fh.write(t.round(3).to_markdown(index=False) + "\n\n")
    print(f"wrote {a.out}/ALARMS.md, alarm_policies.csv, alarm_policies_chosen.json")


if __name__ == "__main__":
    main()
