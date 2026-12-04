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
import os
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
    ap.add_argument("--steps", type=int, default=600)
    ap.add_argument("--lr", type=float, default=5e-5)
    ap.add_argument("--crb_dirs", nargs="*", default=[])
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()
    check_args(a)
    py, cov = sys.executable, [] if a.no_covariates else ["--covariates"]
    ck = os.path.join(a.root, "checkpoints")
    frames = []
    for n in a.n_units:
        for us in a.unit_seeds:
            tag = f"n{n or 'all'}_u{us}"
            res = os.path.join(a.root, tag)
            name = (M5.split("/")[-1] + f"-ft-n{n or 'all'}-u{us}" + ("" if a.no_covariates else "+cov")
                    + (f"+ew{a.smooth}" if a.smooth > 1 else ""))
            for ds in a.datasets:
                run([py, "finetune.py", "--dataset", ds, "--out", ck, "--n_units", str(n), "--unit_seed", str(us),
                     "--smooth", str(a.smooth), "--steps", str(a.steps), "--lr", str(a.lr), "--device", a.device, *cov])
            common = ["--out", res, "--datasets", *a.datasets, "--n_units", str(n), "--unit_seed", str(us),
                      "--device", a.device, "--save_quantiles"]
            run([py, "run_zero_shot.py", *common, "--models", "hi-direct"])
            run([py, "run_zero_shot.py", *common, "--smooth", str(a.smooth), "--models", "drift30", "naive"])
            run([py, "run_zero_shot.py", *common, "--smooth", str(a.smooth), *cov, "--models",
                 f"timestral:{M5}", f"timestral-ft:{ck}/{{dataset}}/{name}"])
            run([py, "calibrate.py", "--results", res])
            run([py, "analyze.py", "--results", res, "--out", os.path.join(res, "analysis"),
                 *(["--crb_dirs", *a.crb_dirs] if a.crb_dirs else [])])
            df = pd.read_csv(os.path.join(res, "analysis", "summary.csv"))
            df.insert(2, "n_units", n or "all")
            df.insert(3, "unit_seed", us)
            frames.append(df)
    out = pd.concat(frames, ignore_index=True)
    out.to_csv(os.path.join(a.root, "stage2_summary.csv"), index=False)
    ft = [os.path.join(dp, "finetune.json") for dp, _, fs in os.walk(ck) if "finetune.json" in fs]
    if ft:
        import json
        rows = []
        for f in ft:
            j = json.load(open(f))
            rows.append({k: j[k] for k in ("dataset", "n_units", "unit_seed", "best_step", "steps_run",
                                           "val_zero_shot", "val_best", "improved", "seconds")}
                        | {"checkpoint": os.path.basename(os.path.dirname(f))})
        pd.DataFrame(rows).sort_values(["dataset", "n_units"]).to_csv(os.path.join(a.root, "finetune_log.csv"),
                                                                       index=False)
    print(f"\nwrote {a.root}/stage2_summary.csv and finetune_log.csv")


if __name__ == "__main__":
    main()
