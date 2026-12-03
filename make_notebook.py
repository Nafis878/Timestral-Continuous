"""Writes colab_t4.ipynb (run once after editing the cells below)."""
import json

CELLS = [
    ("md", "# Timestral-Continuous on a Colab T4 (Stage 1c: Timestral-5M, calibrated on validation units)\nRuntime → Change runtime type → **T4 GPU**, then run the cells in "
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
z = shutil.make_archive("/content/tc_stage1c_analysis", "zip", f"{RES}/analysis")
files.download(z)"""),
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
