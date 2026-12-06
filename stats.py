"""Paired significance tests for the few-unit results (CPU, seconds; reads stage2_summary.csv only).

A cell is one (data set, N, unit draw). In every cell the compared models are scored on the same test readouts,
so model A and model B form a pair. For each metric (lower is better) and comparison this reports

  cells, A wins / B wins, mean and median difference A - B,
  95% bootstrap CI of the mean difference, resampling DATA SETS (then cells within them): cells of one data set
      share the test units, so they are not independent,
  Wilcoxon signed-rank p (two-sided) and sign-test p, Holm-adjusted over all comparisons of the metric.

Models are named by family (`--a` / `--b`):
  ft        fine-tuned Timestral-5M (pretrained init)          scratch   same architecture trained from scratch
  zs        zero-shot Timestral-5M                             wiener    Bayesian Wiener degradation model
  drift     drift30                                            chronos2 / bolt   Chronos-2 / Chronos-Bolt zero-shot
  rulix     RULix (raw sensors, its own distribution)          rulix@pit the same after validation PIT recalibration
  <M>       supervised model M trained on the same N units (TSMixer, DAST, LSTM, HistGB)
  <M>@resid the same with validation-residual distribution     best-sup  per cell, the best of the four (chosen
                                                                         on TEST: favours the supervised side)
  <M>-all   supervised model M trained on all units
Distributional variant of the HI-based models: the one with the lowest validation CRPS in the run's
calibration.json (raw / @pit / @thr / @thr+pit) when --runs is given, otherwise @pit.

  python stats.py --summary stage2_summary.csv --runs <stage2 root or unzipped folder> --out stats
"""

import argparse
import glob
import json
import os
import re

import numpy as np
import pandas as pd
from scipy.stats import binomtest, wilcoxon

SUP = ["TSMixer", "DAST", "LSTM", "HistGB"]
HI_FAMILIES = {                      # family -> regex on the model name without its variant suffix
    "ft": r"Timestral-5M-ft-n\d+-u\d+\+cov\+ew10",
    "scratch": r"Timestral-5M-scratch-n\d+-u\d+\+cov\+ew10",
    "zs": r"Timestral-5M\+cov\+ew10",
    "wiener": r"wiener\+ew10",
    "drift": r"drift30\+ew10",
    "chronos2": r"chronos-2\+cov\+ew10",
    "bolt": r"chronos-bolt-\w+\+ew10",
    "rulix": (r"rulix", ""),          # RULix foundation model as published (its own distribution, raw)
    "rulix@pit": (r"rulix", "@pit"),  # the same after our validation PIT recalibration
}
VARIANTS = {"val_crps_raw": "", "val_crps_pit": "@pit", "val_crps_thr": "@thr", "val_crps_thr_pit": "@thr+pit"}
METRICS = ["rmse", "crps", "rmse_le30", "hyst_missed", "hyst_false_alarms"]


def chosen_variants(runs):
    """{(run folder, data set, base model): suffix} from every <runs>/n*_u*/calibration.json."""
    out = {}
    for f in glob.glob(os.path.join(runs, "n*_u*", "calibration.json")):
        tag = os.path.basename(os.path.dirname(f))
        for ds, models in json.load(open(f)).items():
            for m, c in models.items():
                vals = {k: c[k] for k in VARIANTS if isinstance(c.get(k), (int, float))}
                if vals:
                    out[(tag, ds, m)] = VARIANTS[min(vals, key=vals.get)]
    return out


def tidy(summaries, variants):
    """Several summaries (e.g. the repo's stage2_summary.csv and a new run's) are merged; a model scored in more
    than one keeps its first occurrence."""
    d = pd.concat([pd.read_csv(f, dtype={"n_units": str}) for f in summaries], ignore_index=True)
    d["unit_seed"] = d["unit_seed"].astype(int)
    d = d.drop_duplicates(subset=["dataset", "model", "n_units", "unit_seed"], keep="first")
    d = d[d["n_units"].astype(str) != "all"].copy()
    d["N"] = d["n_units"].astype(int)
    rows = []
    for (ds, n, us), g in d.groupby(["dataset", "N", "unit_seed"]):
        tag = f"n{n}_u{us}"
        by = g.set_index("model")
        for fam, rx in HI_FAMILIES.items():
            rx, fixed = rx if isinstance(rx, tuple) else (rx, None)
            bases = [m for m in by.index if re.fullmatch(rx, m)]
            for b in bases:
                suf = fixed if fixed is not None else variants.get((tag, ds, b), "@pit")
                if b + suf in by.index:
                    rows.append({"dataset": ds, "N": n, "draw": us, "family": fam, "variant": suf or "raw",
                                 **by.loc[b + suf, METRICS].to_dict()})
        for m in SUP:
            for fam, name in ((m, f"{m}-n{n}-u{us}"), (m + "@resid", f"{m}-n{n}-u{us}@resid"), (m + "-all", m)):
                if name in by.index:
                    rows.append({"dataset": ds, "N": n, "draw": us, "family": fam, "variant": "",
                                 **by.loc[name, METRICS].to_dict()})
    t = pd.DataFrame(rows)
    best = []                                            # oracle best supervised per cell and metric
    for fam, members in (("best-sup", SUP), ("best-sup@resid", [m + "@resid" for m in SUP])):
        for (ds, n, us), g in t[t["family"].isin(members)].groupby(["dataset", "N", "draw"]):
            best.append({"dataset": ds, "N": n, "draw": us, "family": fam, "variant": "test-oracle",
                         **{k: g[k].min() for k in METRICS}})
    return pd.concat([t, pd.DataFrame(best)], ignore_index=True)


def holm(p):
    p = np.asarray(p, float)
    ok = np.isfinite(p)
    out = np.full_like(p, np.nan)
    idx = np.flatnonzero(ok)[np.argsort(p[ok])]
    m, run = len(idx), 0.0
    for r, i in enumerate(idx):
        run = max(run, min(1.0, (m - r) * p[i]))
        out[i] = run
    return out


def cluster_ci(diff, groups, n_boot=5000, seed=0):
    rng = np.random.default_rng(seed)
    ug = np.unique(groups)
    byg = [diff[groups == g] for g in ug]
    stats = []
    for _ in range(n_boot):
        pick = rng.integers(0, len(ug), len(ug))
        stats.append(np.mean(np.concatenate([rng.choice(byg[i], len(byg[i])) for i in pick])))
    return np.percentile(stats, [2.5, 97.5])


def compare(t, a, b, metric, subset):
    x = t[(t["family"] == a)].set_index(["dataset", "N", "draw"])[metric]
    y = t[(t["family"] == b)].set_index(["dataset", "N", "draw"])[metric]
    j = pd.concat([x.rename("a"), y.rename("b")], axis=1).dropna()
    if subset == "turbofan":
        j = j[j.index.get_level_values("dataset") != "SCANIA"]
    if len(j) < 3:
        return None
    dif = (j["a"] - j["b"]).to_numpy()
    wins, losses = int((dif < 0).sum()), int((dif > 0).sum())
    try:
        pw = wilcoxon(dif).pvalue if np.any(dif != 0) else 1.0
    except ValueError:
        pw = np.nan
    ps = binomtest(wins, wins + losses).pvalue if wins + losses else 1.0
    lo, hi = cluster_ci(dif, j.index.get_level_values("dataset").to_numpy())
    return {"metric": metric, "subset": subset, "A": a, "B": b, "cells": len(j), "A_wins": wins, "B_wins": losses,
            "A_mean": j["a"].mean(), "B_mean": j["b"].mean(), "mean_diff": dif.mean(), "median_diff": np.median(dif),
            "ci_lo": lo, "ci_hi": hi, "p_wilcoxon": pw, "p_sign": ps}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--summary", nargs="+", required=True, help="one or more stage2_summary.csv files")
    ap.add_argument("--runs", default="", help="folder with n*_u*/calibration.json; with --variant val, each "
                                                "HI-based model uses its validation-chosen variant")
    ap.add_argument("--variant", choices=["pit", "val"], default="pit",
                    help="pit (default, as in the paper's tables): every HI-based model at @pit; "
                         "val: the variant with the lowest validation CRPS (sensitivity analysis)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--a", nargs="+", default=["ft"])
    ap.add_argument("--b", nargs="+", default=["best-sup", "TSMixer", "DAST", "LSTM", "HistGB", "TSMixer@resid",
                                               "zs", "scratch", "wiener", "drift", "chronos2", "bolt", "rulix",
                                               "rulix@pit", "TSMixer-all"])
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t = tidy(a.summary, chosen_variants(a.runs) if a.runs and a.variant == "val" else {})
    t.to_csv(os.path.join(a.out, "cells.csv"), index=False)
    rows = []
    for metric in METRICS:
        part = []
        for subset in ("turbofan", "all"):
            for x in a.a:
                # point models: their CRPS is the MAE, so CRPS compares with the residual-calibrated versions
                bs = [y + "@resid" if metric == "crps" and (y in SUP or y == "best-sup") else y for y in a.b]
                for yy in dict.fromkeys(bs):
                    if yy == x:
                        continue
                    r = compare(t, x, yy, metric, subset)
                    if r:
                        part.append(r)
        if part:
            pdf = pd.DataFrame(part)
            pdf["p_wilcoxon_holm"] = holm(pdf["p_wilcoxon"])
            pdf["p_sign_holm"] = holm(pdf["p_sign"])
            rows.append(pdf)
    res = pd.concat(rows, ignore_index=True)
    res.to_csv(os.path.join(a.out, "stats.csv"), index=False)
    with open(os.path.join(a.out, "STATS.md"), "w", encoding="utf-8") as fh:
        fh.write("# Paired tests, A vs B per (data set, N, unit draw); negative difference = A better\n\n"
                 "CI: 95% bootstrap over data sets then cells. p: two-sided, Holm-adjusted within each metric.\n\n")
        for (metric, subset), g in res.groupby(["metric", "subset"], sort=False):
            fh.write(f"## {metric} ({subset})\n\n")
            cols = ["A", "B", "cells", "A_wins", "B_wins", "A_mean", "B_mean", "mean_diff", "ci_lo", "ci_hi",
                    "p_wilcoxon_holm", "p_sign_holm"]
            fh.write(g[cols].round(4).to_markdown(index=False) + "\n\n")
    print(f"wrote {a.out}/STATS.md, stats.csv, cells.csv")
    show = res[(res["subset"] == "turbofan") & res["metric"].isin(["rmse", "crps"])]
    print(show[["metric", "A", "B", "cells", "A_wins", "B_wins", "mean_diff", "ci_lo", "ci_hi",
                "p_wilcoxon_holm"]].round(4).to_string(index=False))


if __name__ == "__main__":
    main()
