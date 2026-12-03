"""Writes colab_t4.ipynb (run once after editing the cells below)."""
import json

CELLS = [
    ("md", "# Timestral-Continuous on a Colab T4\nRuntime → Change runtime type → **T4 GPU**, then run the cells in "
           "order. Works from any Google account: code, data and weights are public. Everything is saved in Google Drive under `MyDrive/Timestral_Continuous/<RUN_NAME>`. After a "
           "disconnect, run all cells again: finished runs are skipped and an interrupted run resumes from its last "
           "checkpoint (saved every minute). Change `RUN_NAME` only to start a completely new run."),
    ("md", "## 1. Mount Drive and set the results folder"),
    ("code", """from google.colab import drive
import os, glob, zipfile
drive.mount("/content/drive")
BASE = "/content/drive/MyDrive/Timestral_Continuous"   # created in whichever Google account is mounted
RUN_NAME = "stage1_zero_shot"                         # keep it to resume; change it for a fresh run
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

# Optional: results finished in another account. Upload stage1_zero_shot_carryover.zip to BASE; finished files are
# then skipped and an interrupted run resumes from its checkpoint. Files already in RES are never overwritten.
carry = f"{BASE}/stage1_zero_shot_carryover.zip"
if os.path.exists(carry):
    with zipfile.ZipFile(carry) as zf:
        new = [n for n in zf.namelist() if not os.path.exists(f"{RES}/{n}")]
        zf.extractall(RES, members=new)
    print(f"carried over {len(new)} result files into {RES}")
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
    ("md", "## 5. Stage 1a: baselines and Timestral-5M (with and without covariates)"),
    ("code", """!python run_zero_shot.py --out "{RES}" --models drift30 hi-direct naive timestral:mistralai/Timestral-5M
!python run_zero_shot.py --out "{RES}" --covariates --models timestral:mistralai/Timestral-5M"""),
    ("md", "## 6. Stage 1b: Timestral-28M and -209M" + chr(10) + "209M with covariates is the heaviest run (9 series per readout). "
           "It runs one data set per process, so all memory is released between data sets, with smaller batches."),
    ("code", """os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"   # less GPU memory fragmentation
!python run_zero_shot.py --out "{RES}" --models timestral:mistralai/Timestral-28M timestral:mistralai/Timestral-209M
for ds in ["CMAPSS-FD001", "CMAPSS-FD002", "CMAPSS-FD003", "CMAPSS-FD004", "PHM08", "SCANIA"]:
    !python run_zero_shot.py --out "{RES}" --covariates --batch 64 --datasets {ds} --models timestral:mistralai/Timestral-209M"""),
    ("md", "## 7. Analysis and download"),
    ("code", """crb_arg = f'"{CRB}"' if CRB else ""
!python analyze.py --results "{RES}" --out "{RES}/analysis" --crb_dirs {crb_arg}
import shutil
from google.colab import files
shutil.copy(f"{RES}/run.log", f"{RES}/analysis/run.log")
z = shutil.make_archive("/content/tc_stage1_analysis", "zip", f"{RES}/analysis")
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
