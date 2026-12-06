"""Writes colab_t4.ipynb (run once after editing the cells below)."""
import json

CELLS = [
    ("md", "# Timestral-Continuous on a Colab T4 (Stage 1c, alarm rules, calibrated supervised models, Stage 2 fine-tuning)\nRuntime → Change runtime type → **T4 GPU**, then run the cells in "
           "order. Works from any Google account: code, data and weights are public. Everything is saved in Google Drive under `MyDrive/Timestral_Continuous/<RUN_NAME>`. After a "
           "disconnect, run all cells again: finished runs are skipped and an interrupted run resumes from its last "
           "checkpoint (saved every minute). Change `RUN_NAME` only to start a completely new run."),
    ("md", "## 1. Mount Drive and set the results folder"),
    ("code", """from google.colab import drive
import os, glob, zipfile
drive.mount("/content/drive")
BASE = "/content/drive/MyDrive/Timestral_Continuous"   # created in whichever Google account is mounted
RUN_NAME = "stage1c_5m"                               # keep it to resume; change it for a fresh run
RES = f"{BASE}/{RUN_NAME}"
CRB_RERUN = f"{BASE}/crb_rerun"                     # retrained supervised models (section 9)
os.environ["TC_DATA"] = f"{BASE}/data"                  # raw data, downloaded once from the pinned public files
os.environ["TC_WEIGHTS"] = "/content/timestral_weights"  # weights on the local disk, NOT on Drive (public, no login)
for d in (RES, os.environ["TC_DATA"]):
    os.makedirs(d, exist_ok=True)

# Optional: the paper-1 supervised predictions (only for the side-by-side comparison; everything else runs without).
# Either share the old CRB_v2 folder with this account and "Add shortcut to My Drive", or put CRB_v2_results.zip in BASE.
def find_crb():
    for c in ["/content/drive/MyDrive/CRB_v2/results", f"{BASE}/CRB_v2/results", "/content/crb/results", "/content/crb"]:
        if glob.glob(f"{c}/**/predictions", recursive=True):
            return c
    z = f"{BASE}/CRB_v2_results.zip"
    if os.path.exists(z):
        zipfile.ZipFile(z).extractall("/content/crb")
        return "/content/crb"
    for pat in ["/content/drive/MyDrive/*/CRB_v2/results", "/content/drive/.shortcut-targets-by-id/*/CRB_v2/results",
                "/content/drive/.shortcut-targets-by-id/*/results", "/content/drive/Shareddrives/*/CRB_v2/results"]:
        for c in glob.glob(pat):
            if glob.glob(f"{c}/**/predictions", recursive=True):
                return c
    return ""
CRB = find_crb()

print("results ->", RES)
print("paper-1 predictions:", CRB or "not found (comparison with supervised models will be skipped)")"""),
    ("md", "## 2. Code and packages"),
    ("code", """import subprocess, sys
W = "/content/Timestral-Continuous"
if os.path.exists(W):
    subprocess.run(["git", "-C", W, "pull", "-q"], check=True)
else:
    subprocess.run(["git", "clone", "-q", "https://github.com/Nafis878/Timestral-Continuous.git", W], check=True)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", f"{W}/requirements.txt"], check=True)
os.chdir(W)
print(subprocess.run(["git", "log", "--oneline", "-1"], capture_output=True, text=True).stdout)"""),
    ("md", "## 3. GPU check, unit tests and smoke test (about 1 min)"),
    ("code", """import torch
assert torch.cuda.is_available(), "No GPU: Runtime -> Change runtime type -> T4 GPU"
print("GPU:", torch.cuda.get_device_name(0))
!python -m pytest -q tests
!python smoke_test.py --timestral --device cuda"""),
    ("md", "## 4. Data (downloaded once into Drive from the pinned public files, about 1.3 GB, 3–10 min)"),
    ("code", """!python download_data.py"""),
    ("md", "## 5. Stage 1c runs (about 30-60 min; mostly the CPU baselines and saving to Drive)\n"
           "Timestral-5M and the baselines, with the HI quantile forecasts saved (needed to re-choose the failure "
           "threshold on validation units), on the raw HI and on a causally smoothed HI (EWMA, span 10 readouts)."),
    ("code", """os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
M5 = "timestral:mistralai/Timestral-5M"
!python run_zero_shot.py --out "{RES}" --save_quantiles --models drift30 hi-direct naive {M5}
!python run_zero_shot.py --out "{RES}" --save_quantiles --covariates --models {M5}
!python run_zero_shot.py --out "{RES}" --save_quantiles --smooth 10 --models drift30 {M5}
!python run_zero_shot.py --out "{RES}" --save_quantiles --smooth 10 --covariates --models {M5}"""),
    ("md", "## 6. Supervised predictions of the benchmark (paper 1)\n"
           "Stored in this repository (`artifacts/crb_predictions`), so no Drive access is needed. Set "
           "`FROM_DRIVE = True` only to copy a newer version from the shared CRB_v2 folder (asks for Google sign-in)."),
    ("code", """FROM_DRIVE = False
CRB = f"{W}/artifacts/crb_predictions"
if FROM_DRIVE or not os.path.isdir(CRB):
    from google.colab import auth
    auth.authenticate_user()
    CRB_FOLDER = "1sc8ZgBiPpHl6xrWHI25Y-7UCHl4DZI64"   # drive.google.com/drive/folders/<this id> (CRB_v2, shared by link)
    !python fetch_crb.py --folder {CRB_FOLDER} --out "{BASE}/CRB_v2"
    CRB = find_crb()
print("paper-1 predictions:", CRB or "NOT FOUND")"""),
    ("md", "## 7. Calibration on validation units, analysis and download"),
    ("code", """!python calibrate.py --results "{RES}"
crb_arg = f'"{CRB}"' if CRB else ""
!python analyze.py --results "{RES}" --out "{RES}/analysis" --crb_dirs {crb_arg}
import shutil
from google.colab import files
for f in ("run.log", "calibration.json"):
    shutil.copy(f"{RES}/{f}", f"{RES}/analysis/{f}")
z = shutil.make_archive("/content/tc_stage1c_vs_crb", "zip", f"{RES}/analysis")
files.download(z)"""),
    ("md", "## 8. (c) Alarm rules with fewer false alarms (CPU, about 10 min)\n"
           "Rules chosen on validation units only (persistence, risk and quantile alarms), compared with the "
           "supervised models under the same fixed rules. Uses the Stage 1c results above."),
    ("code", """assert all(v in globals() for v in ("RES", "CRB", "CRB_RERUN", "W")), "run cells 1, 2 and 6 first (runtime was restarted)"
import shutil
from google.colab import files
!python alarm_policy.py --results "{RES}" --out "{RES}/alarms" --crb_dirs "{CRB_RERUN}" "{CRB}"
z = shutil.make_archive("/content/tc_alarms", "zip", f"{RES}/alarms")
files.download(z)"""),
    ("md", "## 9. (a) Supervised models with validation-calibrated uncertainty (GPU, about 2-3 h)\n"
           "Retrains benchmark models with the benchmark's own code (pinned commit, read-only) and saves their "
           "validation predictions too, so each gets a predictive distribution from its validation residuals "
           "(`<model>@resid`): the fair counterpart of Timestral `@pit`. Resumable."),
    ("code", """assert all(v in globals() for v in ("RES", "CRB", "CRB_RERUN", "W")), "run cells 1, 2 and 6 first (runtime was restarted)"
import shutil
from google.colab import files
os.makedirs(f"{RES}/analysis_resid", exist_ok=True)
!python crb_rerun.py --out "{CRB_RERUN}" --models TSMixer DAST LSTM HistGB --seeds 42 43 44
!python analyze.py --results "{RES}" --out "{RES}/analysis_resid" --crb_dirs "{CRB_RERUN}" "{CRB}"
!python alarm_policy.py --results "{RES}" --out "{RES}/alarms" --crb_dirs "{CRB_RERUN}" "{CRB}"
for f in ("runs.jsonl",):
    if os.path.exists(f"{CRB_RERUN}/{f}"):
        shutil.copy(f"{CRB_RERUN}/{f}", f"{RES}/analysis_resid/crb_rerun_{f}")
shutil.copytree(f"{RES}/alarms", f"{RES}/analysis_resid/alarms", dirs_exist_ok=True)
z = shutil.make_archive("/content/tc_supervised_calibrated", "zip", f"{RES}/analysis_resid")
files.download(z)"""),
    ("md", "## 10. (b) Stage 2: fine-tuning Timestral-5M on N failed units (GPU, about 1 h per N)\n"
           "For N = 5, 10, 20 and all training units: fine-tune on each data set, then compare the fine-tuned "
           "model, zero-shot Timestral and the baselines (all on the same N-unit health index) with the supervised "
           "models. Resumable; drop values from `--n_units` to save time.\n"
           "The supervised models are also retrained on the same N units (`<model>-n<N>-u<seed>`), three unit draws."),
    ("code", """assert all(v in globals() for v in ("BASE", "CRB", "CRB_RERUN", "W")), "run cells 1, 2 and 6 first (runtime was restarted)"
import shutil
from google.colab import files
S2, CRB_N = f"{BASE}/stage2", f"{BASE}/crb_rerun_n"
!python crb_rerun.py --out "{CRB_N}" --n_units 5 10 20 --unit_seeds 0 1 2 --seeds 42
r = subprocess.run([sys.executable, "stage2.py", "--root", S2, "--n_units", "5", "10", "20", "--unit_seeds", "0", "1", "2",
                    "--crb_n_root", CRB_N, "--crb_dirs", CRB_RERUN, CRB])
if r.returncode:
    print("\\n*** some runs FAILED (see above); the zip below has only the runs that finished ***")
shutil.rmtree("/content/tc_stage2", ignore_errors=True)
os.makedirs("/content/tc_stage2", exist_ok=True)
for f in ("stage2_summary.csv", "finetune_log.csv"):
    if os.path.exists(f"{S2}/{f}"):
        shutil.copy(f"{S2}/{f}", f"/content/tc_stage2/{f}")
for d in sorted(glob.glob(f"{S2}/n*_u*")):
    if os.path.isdir(f"{d}/analysis"):
        shutil.copytree(f"{d}/analysis", f"/content/tc_stage2/{os.path.basename(d)}", dirs_exist_ok=True)
if os.path.exists(f"{CRB_N}/runs.jsonl"):
    shutil.copy(f"{CRB_N}/runs.jsonl", "/content/tc_stage2/crb_rerun_n_runs.jsonl")
z = shutil.make_archive("/content/tc_stage2", "zip", "/content/tc_stage2")
files.download(z)"""),
    ("md", "## 11. Controls for the paper (GPU, about 7 h; resumable)\n"
           "Same architecture trained from scratch (does pretraining matter?), a Bayesian Wiener degradation model "
           "and Chronos-2 / Chronos-Bolt zero-shot, all on the same N-unit health index, then paired tests."),
    ("code", """S2, CRB_N = f"{BASE}/stage2", f"{BASE}/crb_rerun_n"
EXTRA = ["wiener", "chronos:amazon/chronos-2", "chronos:amazon/chronos-bolt-base"]
for SEED in ("0", "1", "2"):
    for args in (["--init", "scratch", "--n_units", "5", "20", *(["0"] if SEED == "0" else [])],
                 ["--n_units", "10"]):
        r = subprocess.run([sys.executable, "stage2.py", "--root", S2, *args, "--unit_seeds", SEED,
                            "--extra_models", *EXTRA, "--crb_n_root", CRB_N, "--crb_dirs", CRB_RERUN, CRB])
        print(f"=== draw {SEED} {args[:2]}:", "FAILED (see above)" if r.returncode else "OK")
!python stats.py --summary "{S2}/stage2_summary.csv" --runs "{S2}" --out "{S2}/stats\""""),
]


def cell(kind, src):
    lines = src.split("\n")
    body = [l + "\n" for l in lines[:-1]] + [lines[-1]]
    if kind == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": body}
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": body}


nb = {"nbformat": 4, "nbformat_minor": 5,
      "metadata": {"accelerator": "GPU", "colab": {"gpuType": "T4", "provenance": []},
                   "kernelspec": {"display_name": "Python 3", "name": "python3"},
                   "language_info": {"name": "python"}},
      "cells": [cell(k, s) for k, s in CELLS]}
json.dump(nb, open("colab_t4.ipynb", "w", encoding="utf-8"), indent=1)
print("wrote colab_t4.ipynb")
