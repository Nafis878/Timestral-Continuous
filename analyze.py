"""Score the stored RUL distributions and (optionally) the supervised models of the companion benchmark.

  python analyze.py --results results/zero_shot \
      --crb_dirs /content/drive/MyDrive/CRB_v2/results /content/drive/MyDrive/CRB_v2/results/scania \
      --out results/analysis

Per data set and model (test split): RMSE / RMSE<=30 of the median RUL, Skill@1/10 (full and below cap),
CRPS, 80 % interval coverage and width, threshold alarms at theta = 30 on the median (plain and hysteresis),
risk alarms with p* chosen on the validation split (cost ratio --ratio), and the maintenance cost on units
observed to failure. Supervised benchmark models are scored on exactly the same (unit, readout) points;
their labels are checked against ours.
"""

import argparse
import glob
import os
import warnings
from collections import defaultdict

import numpy as np
import pandas as pd

from tcl import metrics as M
from tcl import supervised as S
from tcl.rul import crps, grid, rul_quantile, risk_within
from tcl.cli import check_args

CRB_NAME = {"CMAPSS-FD001": ("CMAPSS-FD001", "FD001"), "CMAPSS-FD002": ("CMAPSS-FD002", "FD002"),
            "CMAPSS-FD003": ("CMAPSS-FD003", "FD003"), "CMAPSS-FD004": ("CMAPSS-FD004", "FD004"),
            "PHM08": ("PHM08",), "SCANIA": ("SCANIA-TTE", "SCANIA")}   # folder names used by the benchmark
P_GRID = np.round(np.arange(0.05, 0.96, 0.05), 2)
THETA = 30


def load(path):
    z = np.load(path)
    d = {k: z[k] for k in z.files if k not in ("Q", "levels", "threshold")}   # quantiles: only calibrate.py needs them
    d["F"] = d["F"].astype(np.float32)
    d["dt"], d["cap"] = float(d["dt"]), float(d["cap"])
    return d


def summarize(d, ratio, p_star=None, point=None):
    """All metrics for one run. `point` overrides the median (supervised point predictions)."""
    y, u, idx, cap, dt = d["y"], d["uid"], d["idx"], d["cap"], d["dt"]
    tf = [bool(d["to_failure"][s][0]) for s in M.by_unit(u)]
    out = {"n": len(y)}
    if point is None:
        F = d["F"]
        med = rul_quantile(F, 0.5, dt, cap)
        lo, hi_ = rul_quantile(F, 0.1, dt, cap), rul_quantile(F, 0.9, dt, cap)
        out.update(crps=float(crps(F, y, dt, cap).mean()), cov80=float(((y >= lo) & (y <= hi_)).mean()),
                   width80=float((hi_ - lo).mean()))
    else:
        med = np.clip(point, 0, cap)
        out.update(crps=float(np.abs(med - y).mean()), cov80=np.nan, width80=np.nan)
    out.update(rmse=M.rmse(med, y), mae=float(np.abs(med - y).mean()))
    crit = y <= 30
    out["rmse_le30"] = M.rmse(med[crit], y[crit]) if crit.any() else np.nan
    for h in (1, 10):
        out[f"skill{h}"] = M.skill_h(med, y, u, idx, h)
        out[f"skill{h}_belowcap"] = M.skill_h(med, y, u, idx, h, cap)
    stage = M.life_stage(y, cap)
    for s, nm in enumerate(("healthy", "degrading", "critical")):
        m = stage == s
        out[f"rmse_{nm}"] = M.rmse(med[m], y[m]) if m.any() else np.nan
    for hyst in (False, True):
        tag = "hyst" if hyst else "plain"
        a = M.alarm_summary(y, u, lambda s, h=hyst: M.alarm_states(med[s], THETA, h), THETA)
        out.update({f"{tag}_{k}": v for k, v in a.items() if k != "n_eligible"})
        c = M.cost_summary(d["y_raw"], u, tf, lambda s, h=hyst: M.alarm_states(med[s], THETA, h), cap, ratio)
        out.update({f"{tag}_{k}": v for k, v in c.items()})
    out["n_eligible"] = a["n_eligible"]
    if point is None and p_star is not None:
        risk = risk_within(d["F"], THETA, dt, cap)
        a = M.alarm_summary(y, u, lambda s: M.alarm_states(risk[s], p_star, above=True), THETA)
        out.update({f"risk_{k}": v for k, v in a.items() if k != "n_eligible"})
        c = M.cost_summary(d["y_raw"], u, tf, lambda s: M.alarm_states(risk[s], p_star, above=True), cap, ratio)
        out.update({f"risk_{k}": v for k, v in c.items()})
        out["p_star"] = p_star
    return out


def choose_p_star(dval, ratio):
    """p* minimising the validation maintenance cost of the risk alarm (ties: the larger p*)."""
    risk = risk_within(dval["F"], THETA, dval["dt"], dval["cap"])
    u = dval["uid"]
    tf = [bool(dval["to_failure"][s][0]) for s in M.by_unit(u)]
    best = None
    for p in P_GRID:
        c = M.cost_summary(dval["y_raw"], u, tf, lambda s, p=p: M.alarm_states(risk[s], p, above=True),
                           dval["cap"], ratio)["cost"]
        if np.isfinite(c) and (best is None or c <= best[0]):
            best = (c, float(p))
    return None if best is None else best[1]


def crb_runs(crb_dirs, crb_names):
    runs, seen = defaultdict(list), set()
    for root, crb_name in ((r, n) for r in crb_dirs for n in crb_names):
        for f in sorted(glob.glob(os.path.join(root, "**", "predictions", crb_name, "*__s*.npz"), recursive=True)):
            real = os.path.realpath(f)
            if real in seen:                       # overlapping --crb_dirs must not count a run twice
                continue
            seen.add(real)
            model, seed = os.path.basename(f)[:-4].split("__s")
            if any(os.path.basename(g)[:-4].split("__s")[1] == seed for g in runs[model]):
                continue                           # the same model and seed in two folders: keep the first
            runs[model].append(f)
    return runs


def subset(d, m):
    n = len(d["y"])
    return {k: (v[m] if isinstance(v, np.ndarray) and v.ndim >= 1 and len(v) == n else v) for k, v in d.items()}


def crb_index(path, d):
    """Map the benchmark's window index onto our readout index. Its windows are one readout apart and end at the
    unit's last readout, but start only once a full window exists, so align from the end of each trajectory."""
    z = np.load(path)
    zu = z["u"].astype(np.int64)
    if "t" in z.files:
        zt = z["t"].astype(np.int64)
    else:                                          # older files: t = position of the window within its unit
        starts = np.flatnonzero(np.r_[True, zu[1:] != zu[:-1]])
        zt = np.arange(len(zu)) - np.repeat(starts, np.diff(np.r_[starts, len(zu)]))
    last = {}
    for uu, ii in zip(d["uid"], d["idx"]):
        last[int(uu)] = max(last.get(int(uu), -1), int(ii))       # our last readout is always scored
    nwin = defaultdict(int)
    for uu in zu:
        nwin[int(uu)] += 1
    key = {}
    for i, (uu, tt) in enumerate(zip(zu, zt)):
        if int(uu) in last:
            key[(int(uu), int(tt) + last[int(uu)] + 1 - nwin[int(uu)])] = i
    return z, key


def common_mask(d, files):
    """Points (unit, readout) present in every supervised prediction file."""
    m = np.ones(len(d["y"]), bool)
    for f in files:
        _, key = crb_index(f, d)
        m &= np.array([(int(a), int(b)) in key for a, b in zip(d["uid"], d["idx"])])
    return m


def match_crb(d, path):
    """Supervised point predictions on our (unit, readout) points; returns (pred, label agreement share)."""
    z, key = crb_index(path, d)
    pos = np.array([key[(int(a), int(b))] for a, b in zip(d["uid"], d["idx"])])
    agree = float((np.abs(z["y"][pos] - d["y"]) < 0.51).mean())
    return z["p"][pos].astype(np.float64), agree


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)  # nan means of metrics that do not apply
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", default="results/zero_shot")
    ap.add_argument("--crb_dirs", nargs="*", default=[])
    ap.add_argument("--crb_models", nargs="*", default=["MeanRUL", "Ridge", "HistGB", "LSTM", "BiLSTM-Attn", "CNN1D",
                                                       "CNN-LSTM", "TCN", "TCN+TCT", "Transformer", "DAST", "TSMixer",
                                                       "CATT", "CATT+TCT", "STAR"])
    ap.add_argument("--extra_crb_models", nargs="*", default=[],
                    help="also scored, but not used to choose the shared test readouts (e.g. TSMixer-n20-u0 from "
                         "crb_rerun.py --n_units, which trains on the same test windows)")
    ap.add_argument("--ratio", type=float, default=10.0, help="cost of an unplanned failure / preventive action")
    ap.add_argument("--out", default="results/analysis")
    a = ap.parse_args()
    check_args(a, results=a.results)
    os.makedirs(a.out, exist_ok=True)
    rows = []
    for ddir in sorted(glob.glob(os.path.join(a.results, "*"))):
        name = os.path.basename(ddir)
        tests = sorted(t for t in glob.glob(os.path.join(ddir, "test__*.npz"))
                       if not t.endswith((".partial.npz", ".tmp.npz")))            # unfinished runs are not scored
        if not tests:
            continue
        data = {os.path.basename(tp)[len("test__"):-4]: load(tp) for tp in tests}
        ref = next(iter(data.values()))
        runs = crb_runs(a.crb_dirs, CRB_NAME[name]) if a.crb_dirs and name in CRB_NAME else {}
        files = [f for m in a.crb_models for f in runs.get(m, [])]
        mask = common_mask(ref, files) if files else np.ones(len(ref["y"]), bool)
        if files:
            print(f"{name}: {mask.sum()} of {len(mask)} scored readouts are also in the supervised predictions")
            if mask.sum() < 0.5 * len(mask):
                print(f"[warn] {name}: too few shared readouts; supervised models skipped for this data set")
                files, runs, mask = [], {}, np.ones(len(ref["y"]), bool)
        for model, d in data.items():
            vp = os.path.join(ddir, f"val__{model}.npz")
            p_star = choose_p_star(load(vp), a.ratio) if os.path.exists(vp) else None
            r = summarize(subset(d, mask), a.ratio, p_star)
            rows.append({"dataset": name, "model": model, "family": "zero-shot", **r})
            print(name, model, {k: round(v, 3) for k, v in r.items() if isinstance(v, float)}, flush=True)
        refm = subset(ref, mask)
        for model in a.crb_models + [m for m in a.extra_crb_models if m not in a.crb_models]:
            per_seed, per_seed_cal = [], []
            for f in sorted(runs.get(model, [])):
                pred, agree = match_crb(refm, f)
                if agree < 0.99:
                    print(f"[warn] {name} {model}: labels agree on only {agree:.1%} of points ({f})")
                per_seed.append(summarize(refm, a.ratio, point=pred))
                zv = S.load_val(f)                         # validation predictions saved by crb_rerun.py
                if zv is not None:
                    dval = S.val_bundle(zv, refm["dt"], refm["cap"])
                    dcal = dict(refm, F=S.residual_cdf(zv["p"], zv["y"], pred, refm["dt"], refm["cap"]))
                    per_seed_cal.append(summarize(dcal, a.ratio, choose_p_star(dval, a.ratio)))
            for tag, ps, fam in ((model, per_seed, "supervised"), (f"{model}@resid", per_seed_cal,
                                                                   "supervised, val-calibrated")):
                if ps:
                    mean = {k: float(np.nanmean([s[k] for s in ps])) for k in ps[0]}
                    rows.append({"dataset": name, "model": tag, "family": f"{fam} ({len(ps)} seeds)", **mean})
                    print(name, tag, fam, round(mean["rmse"], 3), round(mean["crps"], 3), flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(a.out, "summary.csv"), index=False)
    cols = ["dataset", "model", "family", "rmse", "rmse_le30", "crps", "cov80", "skill1", "skill10",
            "skill10_belowcap", "plain_realarms", "plain_missed", "plain_cost", "risk_missed", "risk_cost", "p_star"]
    cols = [c for c in cols if c in df.columns]
    with open(os.path.join(a.out, "SUMMARY.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# Zero-shot RUL from health-index forecasts (theta = {THETA}, cost ratio {a.ratio:g})\n\n")
        fh.write(df[cols].round(3).to_markdown(index=False))
        fh.write("\n")
    print(df[cols].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
