"""Writes colab_t4.ipynb (run once after editing the cells below)."""
import json

CELLS = [
    ("md", "# Timestral-Continuous on a Colab T4\nRuntime → Change runtime type → **T4 GPU**, then run the cells in "
           "order. Results and the data cache live in Google Drive, so a disconnect loses nothing: rerun cells 1–3 "
           "and continue (finished runs are skipped)."),
    ("md", "## 1. Mount Drive and set paths"),
    ("code", '''from google.colab import drive
import os
drive.mount("/content/drive", force_remount=True)
DRIVE = "/content/drive/MyDrive/TC"                      # results + data cache of this project
CRB = "/content/drive/MyDrive/CRB_v2/results"            # stored predictions of the companion benchmark (optional)
os.environ["TC_DATA"] = f"{DRIVE}/data"
RES = f"{DRIVE}/results"
os.makedirs(RES, exist_ok=True)
print("results ->", RES, "| benchmark predictions found:", os.path.isdir(CRB))'''),
    ("md", "## 2. Code and packages"),
    ("code", '''import subprocess, sys
W = "/content/Timestral-Continuous"
if os.path.exists(W):
    subprocess.run(["git", "-C", W, "pull", "-q"], check=True)
else:
    subprocess.run(["git", "clone", "-q", "https://github.com/Nafis878/Timestral-Continuous.git", W], check=True)
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", f"{W}/requirements.txt"], check=True)
os.chdir(W)
print(subprocess.run(["git", "log", "--oneline", "-1"], capture_output=True, text=True).stdout)'''),
    ("md", "## 3. GPU check, unit tests and smoke test (about 1 min)"),
    ("code", '''import torch
assert torch.cuda.is_available(), "No GPU: Runtime -> Change runtime type -> T4 GPU"
print("GPU:", torch.cuda.get_device_name(0))
!python -m pytest -q tests
!python smoke_test.py --timestral --device cuda'''),
    ("md", "## 4. Data (once; cached in Drive — the SCANIA readouts are ~1.2 GB)"),
    ("code", '''!python download_data.py'''),
    ("md", "## 5. Stage 1a — baselines and Timestral-5M on every data set (val + test, every readout)"),
    ("code", '''!python run_zero_shot.py --out {RES}/zero_shot --models drift30 hi-direct naive timestral:mistralai/Timestral-5M
!python run_zero_shot.py --out {RES}/zero_shot --covariates --models timestral:mistralai/Timestral-5M'''),
    ("md", "## 6. Stage 1b — larger Timestral models (the run log prints an ETA per data set)"),
    ("code", '''!python run_zero_shot.py --out {RES}/zero_shot --models timestral:mistralai/Timestral-28M timestral:mistralai/Timestral-209M
!python run_zero_shot.py --out {RES}/zero_shot --covariates --models timestral:mistralai/Timestral-209M'''),
    ("md", "## 7. Analysis (adds the supervised benchmark models on the same points if their predictions are in Drive)"),
    ("code", '''crb = [CRB] if os.path.isdir(CRB) else []
!python analyze.py --results {RES}/zero_shot --out {RES}/analysis --crb_dirs {" ".join(crb)}
import shutil
from google.colab import files
shutil.copy(f"{RES}/zero_shot/run.log", f"{RES}/analysis/run.log")
z = shutil.make_archive("/content/tc_analysis", "zip", f"{RES}/analysis")
files.download(z)'''),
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
