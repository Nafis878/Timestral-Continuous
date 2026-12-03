# Stored artifacts

These files let anyone rebuild the result tables without a GPU or access to any Google Drive.

| folder | content |
|---|---|
| `crb_predictions/` | Paper 1 (Continuous RUL Benchmark) supervised test predictions: C-MAPSS FD001–FD004 and PHM08 (15 models × seeds 42–46) and SCANIA (`SCANIA-TTE`, 14 models × 10 seeds), with their leaderboards. Each file holds `y`, `p` (point RUL), `u` (unit) and `t` (window index). Test predictions only: validation predictions were not saved. |
| `stage1_zero_shot/` | Stage 1 per-readout outputs (`<split>__<model>.npz`, the failure CDF `F`, labels and unit/readout indices) for Timestral-5M, 5M+cov, 28M and 209M, and for the drift30, naive and hi-direct baselines, plus each data set's `health_index.json`. Run of 2026-12-02 on a Colab T4. Timestral-209M+cov is left out: it was dropped and its FD004 test run is incomplete. |
| `analysis/stage1_20261203/` | Stage 1 tables (`SUMMARY.md`, `summary.csv`) and `remap.py`, which renamed the flattened Drive download by readout count. |
| `analysis/stage1c_20261203/` | Stage 1c (Timestral-5M, validation-calibrated: `@pit`, `@thr`, `@thr+pit`, `+ew10` smoothing) tables, `calibration.json` and `run.log`, without the supervised models. |
| `analysis/stage1c_vs_crb_full_20261203/` | Colab run of 2026-12-03: every Stage 1c variant (`@pit`, `@thr`, `@thr+pit`, `+ew10`, with and without covariates) against the 15 supervised models on the shared test readouts. Main table of the paper. |
| `analysis/stage1c_vs_crb_20261203/` | Stage 1 zero-shot + `@pit` against the supervised models, scored on the shared test readouts. |

The Stage 1c quantile files (`--save_quantiles`, several GB) are not stored here; `run_zero_shot.py` recreates them.

Rebuild the comparison table (about 2 min on a CPU):

```bash
cp -r artifacts/stage1_zero_shot /tmp/s1
python calibrate.py --results /tmp/s1
python analyze.py --results /tmp/s1 --out /tmp/s1_analysis --crb_dirs artifacts/crb_predictions
```
