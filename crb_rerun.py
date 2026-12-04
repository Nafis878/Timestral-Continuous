"""Retrain benchmark (paper 1) models with the benchmark's own code, saving validation AND test predictions.

The companion benchmark stored test predictions only, so its point models could not be given calibrated
uncertainty. This script checks out the benchmark code at a pinned commit (read-only; nothing is pushed there),
trains the requested (data set, model, seed) runs with its own `make_model`, `build_bundle` and `evaluate`, and
writes

  <out>/predictions/<data set>/<model>__s<seed>.npz       test windows      (y, p, u, t), as in the benchmark
  <out>/predictions_val/<data set>/<model>__s<seed>.npz   validation windows (y, p, u, t)

`analyze.py --crb_dirs <out>` and `alarm_policy.py` then add `<model>@resid`: the model with a predictive
distribution from its validation residuals (tcl/supervised.py). Resumable: finished runs are skipped.
The large SCANIA readout file is linked from TC_DATA (download_data.py), so Git LFS is not needed.

  python crb_rerun.py --out /content/drive/MyDrive/Timestral_Continuous/crb_rerun \
      --datasets FD001 FD002 FD003 FD004 PHM08 SCANIA-TTE --models TSMixer DAST LSTM HistGB --seeds 42 43 44
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import traceback

import numpy as np
from tcl.cli import check_args

CRB_REPO = "https://github.com/Nafis878/Continuous-.git"
CRB_COMMIT = "9a1ccdcbc7e30e980822e35166f2432da02dc903"     # the benchmark version whose test predictions are stored
SPARSE = ["ml_pipeline", "CMAPSS", "PHM08", "SCANIA-Component-X"]
SCANIA_BIG = "SCANIA-Component-X/data/train_operational_readouts.csv"


def sh(*cmd, cwd=None, env=None):
    subprocess.run(list(cmd), check=True, cwd=cwd, env=env)


def checkout(dst):
    """Sparse, LFS-free checkout of the pinned benchmark commit."""
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1")
    if not os.path.isdir(os.path.join(dst, ".git")):
        os.makedirs(dst, exist_ok=True)
        sh("git", "init", "-q", cwd=dst, env=env)
        sh("git", "remote", "add", "origin", CRB_REPO, cwd=dst, env=env)
        sh("git", "sparse-checkout", "set", *SPARSE, cwd=dst, env=env)
    have = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dst, capture_output=True, text=True).stdout.strip()
    if have != CRB_COMMIT:
        sh("git", "fetch", "-q", "--depth", "1", "origin", CRB_COMMIT, cwd=dst, env=env)
        sh("git", "checkout", "-q", CRB_COMMIT, cwd=dst, env=env)
    print(f"benchmark code: {CRB_REPO} @ {CRB_COMMIT[:7]} in {dst}", flush=True)


def link_data(dst):
    """Use the raw files already downloaded by download_data.py (TC_DATA) where the checkout has LFS pointers."""
    data = os.environ.get("TC_DATA", "data")
    for rel in [SCANIA_BIG]:
        tgt, src = os.path.join(dst, rel), os.path.join(data, rel)
        small = (not os.path.exists(tgt)) or os.path.getsize(tgt) < 4096
        if small and os.path.exists(src):
            if os.path.lexists(tgt):
                os.remove(tgt)
            try:
                os.symlink(os.path.abspath(src), tgt)
            except OSError:
                shutil.copyfile(src, tgt)
            print(f"linked {rel} from {data}", flush=True)
        elif small:
            print(f"[warn] {rel} is missing (run download_data.py first); SCANIA-TTE will fail", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--crb_dir", default="/content/crb_code", help="where the benchmark code is checked out")
    ap.add_argument("--datasets", nargs="+", default=["FD001", "FD002", "FD003", "FD004", "PHM08", "SCANIA-TTE"])
    ap.add_argument("--models", nargs="+", default=["TSMixer", "DAST", "LSTM", "HistGB"])
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44])
    ap.add_argument("--epochs", type=int, default=None, help="default: the benchmark's")
    ap.add_argument("--patience", type=int, default=None, help="default: the benchmark's")
    ap.add_argument("--n_units", type=int, nargs="+", default=[0],
                    help="train on N training units only (0 = all). The units are the ones Timestral is fine-tuned on "
                         "(tcl.data.subset_train: same split, same draw); runs are saved as <model>-n<N>-u<unit seed>")
    ap.add_argument("--unit_seeds", type=int, nargs="+", default=[0])
    a = ap.parse_args()
    check_args(a)

    checkout(a.crb_dir)
    link_data(a.crb_dir)
    sys.path.insert(0, os.path.join(a.crb_dir, "ml_pipeline"))
    import run_benchmark as RB                               # noqa: E402  (benchmark code, pinned)
    from benchmark import ALL_DATASETS, _predict, build_bundle, evaluate  # noqa: E402

    epochs = a.epochs or RB.EPOCHS
    patience = a.patience or RB.PATIENCE
    os.makedirs(a.out, exist_ok=True)
    log_path = os.path.join(a.out, "runs.jsonl")
    subsets = [(n, us) for n in a.n_units for us in (a.unit_seeds if n else [0])]
    for ds in a.datasets:
        pack = None
        for n, us in subsets:
            sfx = f"-n{n}-u{us}" if n else ""
            todo = [(m, s) for m in a.models for s in a.seeds
                    if not all(os.path.exists(os.path.join(a.out, p, ds, f"{m}{sfx}__s{s}.npz"))
                               for p in ("predictions", "predictions_val"))]
            if not todo:
                print(f"=== {ds}{sfx}: all runs done", flush=True)
                continue
            pack = pack or ALL_DATASETS[ds]()
            p = dict(pack)
            units = sorted(pack["train_df"]["unit"].unique().tolist())
            if n and n < len(units):                     # = tcl.data.subset_train (units sorted by id)
                rng = np.random.default_rng(1000 + us)
                keep = [units[i] for i in np.sort(rng.choice(len(units), n, replace=False))]
                p["train_df"] = pack["train_df"][pack["train_df"]["unit"].isin(keep)].reset_index(drop=True)
            else:
                keep = units
            bundle = build_bundle(p)
            print(f"=== {ds}{sfx}: {len(keep)} training units ({len(np.unique(bundle['u_train']))} with a full "
                  f"window), windows train/val/test {len(bundle['y_train'])}/{len(bundle['y_val'])}/"
                  f"{len(bundle['y_test'])}, {len(todo)} runs to do", flush=True)
            run_all(a, ds, sfx, n, us, keep if n else None, todo, bundle, RB, _predict, evaluate, epochs, patience,
                    log_path)
    print("done", flush=True)


def run_all(a, ds, sfx, n, us, keep, todo, bundle, RB, _predict, evaluate, epochs, patience, log_path):
    """Train, predict (test and validation windows) and save every (model, seed) in todo."""
    for m, s in todo:
        t0 = time.time()
        try:
            model = RB.make_model(m, s, bundle, epochs, patience)
            row, test = evaluate(model, bundle, return_predictions=True)
            pv = _predict(model, bundle["X_val"], bundle["u_val"], bundle.get("t_val"))
            val = {"y": np.asarray(bundle["y_val"], np.float32), "p": pv.astype(np.float32),
                   "u": np.asarray(bundle["u_val"]).astype(np.int64),
                   # readout index, as in the stored test files (irregular data keep real time in t_val)
                   "t": np.asarray(bundle.get("c_val", bundle["t_val"])).astype(np.int64)}
            for sub, arrs in (("predictions", test), ("predictions_val", val)):
                d = os.path.join(a.out, sub, ds)
                os.makedirs(d, exist_ok=True)
                tmp = os.path.join(d, f"{m}{sfx}__s{s}.tmp.npz")
                np.savez_compressed(tmp, **arrs)
                os.replace(tmp, os.path.join(d, f"{m}{sfx}__s{s}.npz"))
            rec = {"dataset": ds, "model": m + sfx, "seed": s, "status": "ok", "rmse": row.get("rmse"),
                   "val_rmse": row.get("val_rmse"), "seconds": round(time.time() - t0, 1),
                   "n_units": n or "all", "unit_seed": us, "units": keep}
            print(f"  {m}{sfx} seed {s}: test RMSE {row['rmse']:.2f}, val RMSE {row['val_rmse']:.2f} "
                  f"({time.time() - t0:.0f}s)", flush=True)
        except Exception as e:  # noqa: BLE001
            traceback.print_exc()
            rec = {"dataset": ds, "model": m + sfx, "seed": s, "status": f"error: {type(e).__name__}: {e}"}
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
