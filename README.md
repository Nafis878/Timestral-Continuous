# Timestral-Continuous

**Forecast, don't regress: foundation-model degradation forecasting for risk-based maintenance across the
engine lifecycle.**

Deep RUL regressors are usually ranked by the accuracy of one point estimate. The companion Continuous RUL
Benchmark found two decision-level failure modes:
- On simulated turbofans, the estimates jitter from cycle to cycle, so alarms flicker.
- On field truck data, the estimates stay optimistic until repair, so most stable alarms are missed.

This repository tests a different route. A time-series foundation model, [Timestral](https://github.com/mistralai/timestral), forecasts a
health index with 21 quantiles. The RUL **distribution** follows by first passage, and maintenance alarms act on
the **risk of failure before the next opportunity** rather than on a point estimate. Stage 1 is zero-shot: Timestral is never trained
on these data.

This is a separate study from the benchmark paper and shares no code with it. It only downloads the same public
raw data files, pinned to a commit. If you point it at the benchmark's stored predictions, it uses them to score the
supervised models on exactly the same test readouts.

## Method (Stage 1)

1. **Health index (HI).** A ridge map from the normalised features to `min(RUL, cap) / cap`.
   - It is fitted on training units, with the ridge strength chosen on validation units.
   - C-MAPSS and PHM08: 14 informative sensors, z-scored per operating regime.
   - SCANIA: log-scaled operational counters.
   - The failure threshold is the mean fitted HI of training readouts with RUL ≤ 5 % of the cap.
2. **Forecast.** At every readout, Timestral forecasts HI over the horizon from the whole history.
   - `--covariates` also feeds the 8 most informative features as past covariates.
   - Irregular readouts (SCANIA) are placed on a time grid, with NaN where no readout exists.
3. **First passage** (`tcl/rul.py`). From the per-step quantiles:
   - G(k) = P(HI_{t+k} ≤ threshold);
   - F(k) = max over j ≤ k of G(j), which is the failure CDF of the RUL.
   - F is the exact first-passage CDF for monotone HI paths, and a lower bound otherwise. Only per-step quantiles are needed, no sample paths.
4. **Decisions.**
   - Threshold alarm on the median RUL (θ = 30), plain and with hysteresis, exactly as in the benchmark.
   - Risk alarm while P(RUL ≤ 30) ≥ p*, with p* chosen on validation units by maintenance cost.
   - Cost per unit observed to failure: 1 + wasted share of life for a preventive action, `ratio` (default 10) for an unplanned failure.

5. **Calibration on validation units** (`calibrate.py`; Timestral itself stays zero-shot).
   - `@thr`: the failure threshold is re-chosen to minimise the validation CRPS of the RUL (needs `--save_quantiles`).
   - `@pit`: the RUL CDF is recalibrated through the empirical CDF of the validation PIT values.
   - `@thr+pit`: both.
   - `--smooth S` smooths the HI causally (EWMA over S readouts) before forecasting, so the trend is easier to see.

**Baselines:**
- `drift30`: linear HI extrapolation;
- `naive`;
- `hi-direct`: the HI read as RUL without forecasting, i.e. the regression ablation;
- the supervised models of the benchmark (DAST, TSMixer, HistGB, …), if their predictions are available.

**Metrics** (scored on the same points for every model):
- RMSE and RMSE≤30 of the median;
- Skill@1 and Skill@10, on full trajectories and below the cap;
- CRPS and the coverage of the 80 % interval;
- re-alarms, false alarms, stable-alarm lead and missed alarms;
- maintenance cost;
- RMSE per life stage: healthy, degrading and critical.

**Data sets:** C-MAPSS FD001–FD004 (official test units), PHM08 (held-out run-to-failure units) and SCANIA Component X
(repaired trucks, time to repair). The unit splits are the benchmark's (seed 42).

## Run on a Colab T4

Open `colab_t4.ipynb` in Colab (File → Open notebook → GitHub → `Nafis878/Timestral-Continuous`) and select **Runtime → Change runtime type → T4 GPU**. It works from any Google account: the code, the pinned data files and the Timestral weights are all public, so no login or token is needed. The paper-1 supervised predictions and the Stage 1 outputs are stored in [`artifacts/`](artifacts/README.md), so every result table can be rebuilt on a CPU without any Drive access; `fetch_crb.py` can still copy a newer version from the shared `CRB_v2` folder. The cells:
1. mount Drive (results go to `MyDrive/Timestral_Continuous/<RUN_NAME>`; the data cache sits next to them; model weights stay on the Colab disk because the Hugging Face cache does not work on Drive);
2. install the packages, with Timestral pinned to a commit;
3. run the tests, plus a smoke test with Timestral-5M on the GPU;
4. download the data once;
5. run Stage 1a, then Stage 1b;
6. write `analysis/SUMMARY.md` and `summary.csv`.

Every run is resumable. Finished `.npz` files are skipped, and an interrupted run continues from its last checkpoint (`*.partial.npz`, saved every `--ckpt_every` seconds, 60 by default). The log prints an ETA per data set, with RAM and peak GPU memory. If the GPU runs out of memory, the batch is halved once and kept at that size (results are identical).

From a shell:

```bash
pip install -r requirements.txt
python -m pytest -q tests && python smoke_test.py --timestral
TC_DATA=data python download_data.py
python run_zero_shot.py --models drift30 hi-direct timestral:mistralai/Timestral-5M --out results/zero_shot
python analyze.py --results results/zero_shot --crb_dirs /path/to/CRB_v2/results --out results/analysis
```

`--max_units 5` gives a quick end-to-end check on real data.

## Run on Kaggle (control experiments)

`kaggle_t4.ipynb` (built by `make_kaggle.py`) runs the paper's controls from this repository alone: the same
Timestral architecture trained from scratch (`stage2.py --init scratch`), a Bayesian Wiener degradation model and
Chronos-2 / Chronos-Bolt zero-shot and the RULix foundation model (`--extra_models ... rulix`, see
`tcl/rulix_baseline.py`; installed pinned with `--no-deps`), with `stage2.py --only_new` so nothing already stored in
`artifacts/analysis` is recomputed, then `stats.py` merges both and runs the paired tests.
Kaggle settings: GPU **T4 x2** (P100 is not supported by current PyTorch), Internet on. Import the notebook
(File → Import notebook → GitHub or upload), set `SEEDS`, then *Save Version → Save & Run All*. Large files stay in
`/tmp/tc`; the results and `tc_controls_draws<seeds>.zip` are in the version's Output.

## Layout

| file | role |
|---|---|
| `tcl/data.py` | pinned download; C-MAPSS / PHM08 / SCANIA loaders with the benchmark's unit splits |
| `tcl/health.py` | health index, ridge strength, failure threshold |
| `tcl/forecasters.py` | Timestral wrapper (optional covariates), drift and naive baselines |
| `tcl/rul.py` | first-passage failure CDF, RUL quantiles and mean, CRPS, PIT, risk |
| `tcl/supervised.py` | validation-residual distributions for point models (`@resid`) |
| `tcl/metrics.py` | Skill@h and alarm metrics (benchmark definitions), risk alarms, costs |
| `run_zero_shot.py` | Stage 1 runner: every readout of the validation and test units → `<data set>/<split>__<model>.npz` |
| `calibrate.py` | threshold and PIT calibration on validation units, written as extra `@variant` results |
| `fetch_crb.py` | copies the benchmark's supervised test predictions from a Drive folder shared by link |
| `artifacts/` | stored supervised predictions (paper 1), Stage 1 outputs and result tables; see `artifacts/README.md` |
| `alarm_policy.py` | alarm rules chosen on validation units; fixed rules for every model |
| `crb_rerun.py` | benchmark models retrained with validation predictions saved |
| `finetune.py`, `stage2.py` | Stage 2 fine-tuning and its driver |
| `analyze.py` | metric tables, p* chosen on validation, matching to the benchmark's supervised predictions |
| `smoke_test.py`, `tests/` | synthetic end-to-end test; unit tests of the first-passage maths |

## Beyond Stage 1

- **Alarm rules** (`alarm_policy.py`, CPU): persistence, risk and quantile alarms chosen on validation units only,
  scored with the benchmark's alarm metrics next to the supervised models under the same fixed rules.
- **Calibrated supervised models** (`crb_rerun.py`, `tcl/supervised.py`): retrains benchmark models with the
  benchmark's own code (pinned commit, read-only) and keeps their validation predictions; `analyze.py` then adds
  `<model>@resid`, a predictive distribution from the model's validation residuals binned by predicted RUL.
- **Stage 2** (`finetune.py`, `stage2.py`): fine-tunes Timestral-5M on the health-index series of N training units
  (out-of-fold HI, pinball loss, the forecaster's own forward pass, early stopping on validation units) and
  compares it with zero-shot Timestral and the supervised models for N = 5, 10, 20 and all units.
- **Stage 3 (planned):** N-CMAPSS at 1 Hz, where whole flights fit in Timestral's 32k-step context.

## Licences

No code licence file is included yet; add one before reuse by others. The Timestral weights are downloaded from the Hugging Face Hub under Mistral AI's Modified MIT
licence. C-MAPSS, PHM08 and N-CMAPSS come from the NASA Prognostics Data Repository. SCANIA Component X:
Kharazian et al., *Scientific Data* 12 (2025) 493.
