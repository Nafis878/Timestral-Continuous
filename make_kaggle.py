"""Writes kaggle_t4.ipynb: the paper's control experiments on a Kaggle GPU, from this repository only.

Run once after editing the cells below:  python make_kaggle.py
"""
import json

CELLS = [
    ("md", "# Timestral-Continuous on Kaggle: control experiments\n"
           "Pretraining control (same architecture trained from scratch), Bayesian Wiener degradation model and "
           "Chronos-2 / Chronos-Bolt zero-shot on the same N-unit health index as the fine-tuned Timestral, and the RULix "
           "foundation model (arXiv 2611.36076) calibrated on the same N units, "
           "then paired tests against the results stored in this repository (`artifacts/analysis`).\n\n"
           "**Settings (right-hand panel):** Accelerator **GPU T4 x2** (not P100: current PyTorch has no P100 "
           "kernels), **Internet on** (needs a phone-verified Kaggle account). Code, data and model weights are "
           "downloaded from public sources; nothing else is needed.\n\n"
           "**How to run:** set `SEEDS` in cell 2, then *Save Version → Save & Run All (Commit)*. The run continues "
           "in the background (limit 12 h) and everything in `/kaggle/working` becomes the version's output. "
           "One unit draw takes about 2–3 h on a T4; three draws in one version take about 7–8 h."),
    ("md", "## 1. Environment, code, packages and data (about 10 min)"),
    ("code", """import os, sys, subprocess, shutil, glob, time, json
REPO = "https://github.com/Nafis878/Timestral-Continuous.git"
COMMIT = ""                                   # empty = latest main; or a commit id to pin the code
W = "/kaggle/working/Timestral-Continuous"    # code (small)
TMP = "/tmp/tc"                               # data, weights, checkpoints, raw results (large; not kept)
OUT = "/kaggle/working"                       # kept as the version's output (Kaggle limit 20 GB)
os.makedirs(TMP, exist_ok=True)

import torch
assert torch.cuda.is_available(), "No GPU: Settings -> Accelerator -> GPU T4 x2"
cap = torch.cuda.get_device_capability(0)
print("GPU:", torch.cuda.get_device_name(0), "capability", cap, "| torch", torch.__version__)
assert cap >= (7, 0), "This GPU (P100) is not supported by the installed PyTorch: choose GPU T4 x2"
TORCH_BEFORE = torch.__version__

if not os.path.isdir(W):
    subprocess.run(["git", "clone", "-q", REPO, W], check=True)
subprocess.run(["git", "-C", W, "fetch", "-q", "origin"], check=True)
subprocess.run(["git", "-C", W, "checkout", "-q", COMMIT or "origin/main"], check=True)
print("code:", subprocess.run(["git", "-C", W, "log", "--oneline", "-1"], capture_output=True, text=True).stdout)
r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", f"{W}/requirements.txt"],
                   capture_output=True, text=True)
print(r.stdout[-2000:], r.stderr[-2000:])
assert r.returncode == 0, "pip install failed (see above)"
# RULix baseline (arXiv 2611.36076), pinned; --no-deps: xlstm needs only torch here, so no installed package changes
r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--no-deps", "--ignore-requires-python",
                    "xlstm==2.0.5", "rulix @ git+https://github.com/FelixSaretzky/RULix@"
                    "09bbd771a35514c11f956f82d44231d393d04922"], capture_output=True, text=True)
print(r.stdout[-2000:], r.stderr[-2000:])
assert r.returncode == 0, "RULix install failed (see above)"
after = subprocess.run([sys.executable, "-c", "import torch; print(torch.__version__)"],
                       capture_output=True, text=True).stdout.strip()
assert after == TORCH_BEFORE, f"pip replaced PyTorch {TORCH_BEFORE} -> {after}: restart the session and tell me"
os.chdir(W)
os.environ.update(TC_DATA=f"{TMP}/data", TC_WEIGHTS=f"{TMP}/weights",
                  PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", PYTHONUNBUFFERED="1")
subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], check=True)
subprocess.run([sys.executable, "download_data.py"], check=True)
subprocess.run([sys.executable, "-c", "import chronos, timestral, rulix; print('chronos + timestral + rulix import OK')"], check=True)
du = shutil.disk_usage(TMP)
print(f"disk free for {TMP}: {du.free / 1e9:.0f} GB")"""),
    ("md", "## 2. Controls, one unit draw per pass (about 2–3 h per draw on a T4)\n"
           "Per draw: N = 5 and 20 train the same Timestral architecture from random weights (and, with draw 0, "
           "all units); every N (5, 10, 20, all) also gets the Wiener model, Chronos-2 / Chronos-Bolt and RULix. The "
           "fine-tuned and zero-shot Timestral, the baselines and the supervised models are not re-run: their "
           "results are in the repository and are merged in section 3."),
    ("code", """SEEDS = ["0", "1", "2"]      # unit draws to run in this version; e.g. ["0"] for a ~3 h version
S2 = f"{TMP}/stage2"
CRB = f"{W}/artifacts/crb_predictions"       # paper-1 supervised predictions (fix the shared test readouts)
EXTRA = ["wiener", "chronos:amazon/chronos-2", "chronos:amazon/chronos-bolt-base", "rulix"]

def run_logged(cmd, log_path):
    with open(log_path, "a", encoding="utf-8") as fh:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        for line in p.stdout:
            print(line, end="")
            fh.write(line)
        return p.wait()

status = {}
t0 = time.time()
for SEED in SEEDS:
    for args in (["--init", "scratch", "--n_units", "5", "20", *(["0"] if SEED == "0" else [])],
                 ["--n_units", "10"]):
        rc = run_logged([sys.executable, "stage2.py", "--root", S2, "--only_new", *args, "--unit_seeds", SEED,
                         "--extra_models", *EXTRA, "--crb_dirs", CRB], f"{OUT}/controls_log.txt")
        key = f"draw {SEED}: " + " ".join(args[:3])
        status[key] = "OK" if rc == 0 else "FAILED (see controls_log.txt)"
        print(f"\\n=== {key}: {status[key]} ({(time.time() - t0) / 3600:.1f} h so far)", flush=True)
print(json.dumps(status, indent=1))"""),
    ("md", "## 3. Merge with the repository's results, paired tests, and the output zip"),
    ("code", """REPO_SUMMARY = f"{W}/artifacts/analysis/stage2_final_20261206/stage2_summary.csv"
res = f"{OUT}/tc_controls"
shutil.rmtree(res, ignore_errors=True); os.makedirs(res)
for f in ("stage2_summary.csv", "finetune_log.csv"):
    if os.path.exists(f"{S2}/{f}"):
        shutil.copy(f"{S2}/{f}", f"{res}/{f}")
for d in sorted(glob.glob(f"{S2}/n*_u*")):
    t = f"{res}/{os.path.basename(d)}"
    if os.path.isdir(f"{d}/analysis"):
        shutil.copytree(f"{d}/analysis", t, dirs_exist_ok=True)
    if os.path.exists(f"{d}/calibration.json"):
        shutil.copy(f"{d}/calibration.json", t)
for d in glob.glob(f"{S2}/checkpoints/*/*"):              # training logs of the scratch models (no weights)
    if os.path.exists(f"{d}/finetune.json"):
        os.makedirs(f"{res}/finetune/{os.path.basename(os.path.dirname(d))}", exist_ok=True)
        shutil.copy(f"{d}/finetune.json", f"{res}/finetune/{os.path.basename(os.path.dirname(d))}/"
                                          f"{os.path.basename(d)}.json")
if os.path.exists(f"{res}/stage2_summary.csv"):
    subprocess.run([sys.executable, "stats.py", "--summary", f"{res}/stage2_summary.csv", REPO_SUMMARY,
                    "--a", "ft", "scratch", "--out", f"{res}/stats"], check=True)
    subprocess.run([sys.executable, "stats.py", "--summary", f"{res}/stage2_summary.csv", REPO_SUMMARY,
                    "--a", "ft", "scratch", "--variant", "val", "--runs", S2, "--out", f"{res}/stats_val"],
                   check=True)
shutil.copy(f"{OUT}/controls_log.txt", res) if os.path.exists(f"{OUT}/controls_log.txt") else None
z = shutil.make_archive(f"{OUT}/tc_controls_draws{''.join(SEEDS)}", "zip", res)
print(sorted(os.listdir(res)))
print("download from the Output tab:", z, f"({os.path.getsize(z) / 1e6:.1f} MB)")"""),
]


def cell(kind, src):
    lines = src.split("\n")
    body = [l + "\n" for l in lines[:-1]] + [lines[-1]]
    if kind == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": body}
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": body}


nb = {"nbformat": 4, "nbformat_minor": 5,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"},
                   "kaggle": {"accelerator": "nvidiaTeslaT4", "isInternetEnabled": True, "isGpuEnabled": True,
                              "language": "python", "sourceType": "notebook"}},
      "cells": [cell(k, s) for k, s in CELLS]}
json.dump(nb, open("kaggle_t4.ipynb", "w", encoding="utf-8"), indent=1)
print("wrote kaggle_t4.ipynb")
