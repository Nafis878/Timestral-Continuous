"""Stage 2 driver: how many failed units does Timestral need? (fine-tuning vs zero-shot vs supervised)

For every N in --n_units (0 = all training units) and every unit subset seed:
  1. finetune.py on each data set (N units; HI, threshold and fine-tuning see only those units)
  2. run_zero_shot.py into <root>/n<N>_u<seed>: the fine-tuned model, zero-shot Timestral-5M and drift30 / naive,
     all on the same N-unit health index (covariates + EWMA smoothing, the best Stage 1c setting), plus hi-direct
  3. calibrate.py (validation units) and analyze.py against the supervised models (--crb_dirs)
  4. <root>/stage2_summary.csv: every model's test metrics with columns n_units and unit_seed
Every step is resumable (finished checkpoints and result files are skipped).

  python stage2.py --root /content/drive/MyDrive/Timestral_Continuous/stage2 --n_units 5 10 20 0 \
      --crb_dirs artifacts/crb_predictions
"""

import argparse
import glob
import os
import re
import subprocess
import sys

import pandas as pd

from tcl import data as D
from tcl.cli import check_args

M5 = "mistralai/Timestral-5M"


def run(cmd):
    print("\n$ " + " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True)
    ap.add_argument("--datasets", nargs="+", default=D.DATASETS)
    ap.add_argument("--n_units", type=int, nargs="+", default=[5, 10, 20, 0])
    ap.add_argument("--unit_seeds", type=int, nargs="+", default=[0])
    ap.add_argument("--smooth", type=int, default=10)
    ap.add_argument("--no_covariates", action="store_true")
    ap.add_argument("--init", choices=["pretrained", "scratch"], default="pretrained",
                    help="scratch: train the same architecture from random weights (control for pretraining)")
    ap.add_argument("--steps", type=int, default=None, help="default 600 (pretrained) / 3000 (scratch)")
    ap.add_argument("--lr", type=float, default=None, help="default 5e-5 (pretrained) / 1e-3 (scratch)")
    ap.add_argument("--extra_models", nargs="*", default=[],
                    help="more forecasters on the same N-unit HI, e.g. wiener chronos:amazon/chronos-2 "
                         "chronos:amazon/chronos-bolt-base (run with the same smoothing and covariates)")
    ap.add_argument("--crb_dirs", nargs="*", default=[])
    ap.add_argument("--crb_n_root", default="", help="crb_rerun.py --n_units output: supervised models trained on "
                                                      "the same N units (<model>-n<N>-u<seed>), scored alongside")
    ap.add_argument("--crb_n_models", nargs="*", default=["TSMixer", "DAST", "LSTM", "HistGB"])
    ap.add_argument("--only_new", action="store_true",
                    help="run only what is new: the --init scratch model and --extra_models (skips fine-tuning the "
                         "pretrained model, zero-shot Timestral, hi-direct, drift30 and naive, whose results are "
                         "already in artifacts/analysis); for a fresh machine such as Kaggle")
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()
    check_args(a)
    scratch = a.init == "scratch"
    steps = a.steps or (3000 if scratch else 600)
    lr = a.lr or (1e-3 if scratch else 5e-5)
    sched = ["--warmup", "100", "--val_every", "100", "--patience", "6"] if scratch else []
    py, cov = sys.executable, [] if a.no_covariates else ["--covariates"]
    ck = os.path.join(a.root, "checkpoints")
    frames, failed = [], []
    for n in a.n_units:
        for us in (a.unit_seeds if n else [0] if 0 in a.unit_seeds else []):   # all units: draws are identical
            tag = f"n{n or 'all'}_u{us}"
            res = os.path.join(a.root, tag)
            name = (M5.split("/")[-1] + ("-scratch" if scratch else "-ft") + f"-n{n or 'all'}-u{us}" + ("" if a.no_covariates else "+cov")
                    + (f"+ew{a.smooth}" if a.smooth > 1 else ""))
            try:
                for ds in (a.datasets if scratch or not a.only_new else []):
                    run([py, "finetune.py", "--dataset", ds, "--out", ck, "--n_units", str(n), "--unit_seed", str(us),
                         "--smooth", str(a.smooth), "--steps", str(steps), "--lr", str(lr), "--device", a.device,
                         "--init", a.init, *sched, *cov])
                common = ["--out", res, "--datasets", *a.datasets, "--n_units", str(n), "--unit_seed", str(us),
                          "--device", a.device, "--save_quantiles"]
                if not a.only_new:
                    run([py, "run_zero_shot.py", *common, "--models", "hi-direct"])
                    run([py, "run_zero_shot.py", *common, "--smooth", str(a.smooth), "--models", "drift30", "naive"])
                ts = ([] if a.only_new else [f"timestral:{M5}"]) + (
                    [f"timestral-ft:{ck}/{{dataset}}/{name}"] if scratch or not a.only_new else [])
                if ts:
                    run([py, "run_zero_shot.py", *common, "--smooth", str(a.smooth), *cov, "--models", *ts])
                if a.extra_models:
                    run([py, "run_zero_shot.py", *common, "--smooth", str(a.smooth), *cov, "--models", *a.extra_models])
                run([py, "calibrate.py", "--results", res])
                crb = ([a.crb_n_root] if a.crb_n_root and n else []) + a.crb_dirs
                extra = [f"{m}-n{n}-u{us}" for m in a.crb_n_models] if a.crb_n_root and n else []
                run([py, "analyze.py", "--results", res, "--out", os.path.join(res, "analysis"),
                     *(["--crb_dirs", *crb] if crb else []), *(["--extra_crb_models", *extra] if extra else [])])
            except subprocess.CalledProcessError as e:       # keep going with the other N / unit seeds
                failed.append(f"{tag}: {' '.join(map(str, e.cmd[1:4]))}")
                print(f"\n[FAILED] {tag} (error above); continuing with the next run", flush=True)
    # summary of EVERY finished run under root (earlier calls with other N / unit seeds included)
    for res in sorted(glob.glob(os.path.join(a.root, "n*_u*"))):
        m = re.fullmatch(r"n(\d+|all)_u(\d+)", os.path.basename(res))
        f = os.path.join(res, "analysis", "summary.csv")
        if m and os.path.exists(f):
            df = pd.read_csv(f)
            df.insert(2, "n_units", m.group(1))
            df.insert(3, "unit_seed", int(m.group(2)))
            frames.append(df)
    if frames:
        pd.concat(frames, ignore_index=True).to_csv(os.path.join(a.root, "stage2_summary.csv"), index=False)
    ft = [os.path.join(dp, "finetune.json") for dp, _, fs in os.walk(ck) if "finetune.json" in fs]
    if ft:
        import json
        rows = []
        for f in ft:
            j = json.load(open(f))
            rows.append({k: j[k] for k in ("dataset", "n_units", "unit_seed", "best_step", "steps_run",
                                           "val_zero_shot", "val_best", "improved", "seconds")}
                        | {"init": j.get("init", "pretrained"), "checkpoint": os.path.basename(os.path.dirname(f))})
        pd.DataFrame(rows).sort_values(["dataset", "n_units"]).to_csv(os.path.join(a.root, "finetune_log.csv"),
                                                                       index=False)
    print(f"\nwrote {a.root}/stage2_summary.csv and finetune_log.csv")
    if failed:
        raise SystemExit("FAILED runs (their errors are printed above):\n  " + "\n  ".join(failed))


if __name__ == "__main__":
    main()
