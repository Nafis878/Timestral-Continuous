"""Post-hoc calibration on validation units only (the forecaster itself stays zero-shot).

For every model with validation and test results in <results>/<data set>/:

  @pit      probability recalibration (Kuleshov et al., 2018): the RUL CDF is mapped through the empirical CDF
            of the validation PIT values, F' = R(F). Works for any stored CDF.
  @thr      the HI failure threshold is re-chosen on the validation units to minimise the mean CRPS of the RUL,
            and the failure CDF is recomputed by first passage. Needs files written with --save_quantiles.
  @thr+pit  both, in that order.

Each variant is written as <split>__<model>@<variant>.npz next to the raw files, so analyze.py scores it like any
other model (and chooses its risk-alarm p* on the validation split). The choices are logged in calibration.json.

  python calibrate.py --results /content/drive/MyDrive/Timestral_Continuous/stage1c_5m
"""

import argparse
import glob
import json
import os

import numpy as np

from tcl.rul import crps, failure_cdf, pit

CHUNK = 4096
P_GRID = np.linspace(0.0, 1.0, 201)


def load(path):
    z = np.load(path)
    return {k: z[k] for k in z.files}


def cdf_from_quantiles(d, thr):
    Q, lv, dt, cap = d["Q"], d["levels"], float(d["dt"]), float(d["cap"])
    return np.concatenate([failure_cdf(Q[i:i + CHUNK].astype(np.float32), lv, thr, dt, cap)
                           for i in range(0, len(Q), CHUNK)])


def mean_crps(F, d):
    return float(crps(F.astype(np.float32), d["y"], float(d["dt"]), float(d["cap"])).mean())


def threshold_candidates(dval, n=41):
    """Thresholds spanning the lower part of the validation HI distribution, plus the training-end default."""
    h = dval["hi_now"].astype(np.float64)
    c = np.quantile(h, np.linspace(0.0, 0.6, n))
    return np.unique(np.r_[c, float(dval["threshold"])])


def fit_pit_map(F, d):
    """R(p) = share of validation PIT values <= p; readouts at the cap are left out (their PIT is censored)."""
    y, cap = d["y"], float(d["cap"])
    keep = y < cap - 1e-9
    u = pit(F[keep].astype(np.float32), y[keep], float(d["dt"]), cap)
    u = np.sort(u)
    R = np.searchsorted(u, P_GRID, side="right") / max(len(u), 1)
    R[0], R[-1] = 0.0, 1.0
    return np.maximum.accumulate(R)


def apply_pit_map(F, R):
    Fn = np.interp(F.astype(np.float64), P_GRID, R).astype(np.float32)
    Fn = np.maximum.accumulate(Fn, axis=1)
    Fn[:, -1] = 1.0
    return Fn


def save(path, d, F):
    keep = {k: v for k, v in d.items() if k not in ("F", "Q", "levels", "threshold")}
    tmp = path[:-4] + ".tmp.npz"
    np.savez_compressed(tmp, F=F.astype(np.float16), **keep)
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", required=True)
    ap.add_argument("--models", nargs="*", default=None, help="only these model labels (default: all)")
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    report = {}
    for ddir in sorted(glob.glob(os.path.join(a.results, "*"))):
        name = os.path.basename(ddir)
        for vp in sorted(glob.glob(os.path.join(ddir, "val__*.npz"))):
            model = os.path.basename(vp)[len("val__"):-4]
            tp = os.path.join(ddir, f"test__{model}.npz")
            if ("@" in model or model.endswith((".partial", ".tmp")) or model == "hi-direct"
                    or not os.path.exists(tp)):                # hi-direct is a point estimate: nothing to calibrate
                continue
            if a.models and model not in a.models:
                continue
            outs = {v: [os.path.join(ddir, f"{s}__{model}@{v}.npz") for s in ("val", "test")]
                    for v in ("pit", "thr", "thr+pit")}
            dv, dt_ = load(vp), load(tp)
            has_q = "Q" in dv and "Q" in dt_
            todo = [v for v, ps in outs.items() if (a.overwrite or not all(map(os.path.exists, ps)))
                    and (has_q or v == "pit")]
            if not todo:
                continue
            rep = {"val_crps_raw": mean_crps(dv["F"], dv)}
            if "pit" in todo:
                R = fit_pit_map(dv["F"], dv)
                Fv, Ft = apply_pit_map(dv["F"], R), apply_pit_map(dt_["F"], R)
                save(outs["pit"][0], dv, Fv)
                save(outs["pit"][1], dt_, Ft)
                rep["val_crps_pit"] = mean_crps(Fv, dv)
            if has_q and ("thr" in todo or "thr+pit" in todo):
                cands = threshold_candidates(dv)
                scores = [mean_crps(cdf_from_quantiles(dv, t), dv) for t in cands]
                thr = float(cands[int(np.argmin(scores))])
                Fv, Ft = cdf_from_quantiles(dv, thr), cdf_from_quantiles(dt_, thr)
                save(outs["thr"][0], dv, Fv)
                save(outs["thr"][1], dt_, Ft)
                R = fit_pit_map(Fv, dv)
                Fv2, Ft2 = apply_pit_map(Fv, R), apply_pit_map(Ft, R)
                save(outs["thr+pit"][0], dv, Fv2)
                save(outs["thr+pit"][1], dt_, Ft2)
                rep.update(threshold_default=float(dv["threshold"]), threshold_chosen=thr,
                           val_crps_thr=float(min(scores)), val_crps_thr_pit=mean_crps(Fv2, dv),
                           candidates=[round(float(c), 4) for c in cands])
            report.setdefault(name, {})[model] = rep
            print(name, model, {k: (round(v, 4) if isinstance(v, float) else "...") for k, v in rep.items()},
                  flush=True)
    path = os.path.join(a.results, "calibration.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    for k, v in report.items():
        old.setdefault(k, {}).update(v)
    json.dump(old, open(path, "w"), indent=1)
    print("calibration choices ->", path)


if __name__ == "__main__":
    main()
