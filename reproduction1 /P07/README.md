# P07 XGBoost baseline reproduction

## What was run

This is a fresh XGBoost baseline run using the authors' public `upstream/src/data_util.py` split/preprocessing utility and the base XGBoost parameters from `upstream/src/xgb_utils.py`. Hyperparameter tuning was disabled. The run uses 7 held-out fields because the published repository explicitly skips `Field8`.

It is a **partial P07 reproduction**: one of the paper's five model families (XGBoost). It is not a full ViT-LSTM/CNN-LSTM rerun and it does not fulfill the team rubric's requirement to reproduce a second surveyed paper.

## Run command

From the package root:

```bash
python reproductions/P07/scripts/run_p07_xgb.py --repo upstream
```

If running on Colab, upload/clone this package or point `--repo` to the extracted upstream folder. Install `numpy`, `pandas`, `scikit-learn`, `rasterio`, `scikit-image`, `torch`, and `xgboost`. The helper has a no-op fallback for missing `tqdm` because the progress display is not needed. The full upstream `main.py` also imports extra neural-model/Optuna packages; this direct XGBoost script avoids those unrelated imports.

## Data actually used

- `upstream/Yield_GEE_S2_ByField/field_images_grouped.csv` (168 metadata rows, 8 field IDs)
- 168 Sentinel-2 TIFFs in `upstream/Yield_GEE_S2_ByField/`
- `upstream/Yield_GEE_TEMP_ByField/field_temps.csv` (72 metadata rows) and 72 temperature TIFFs
- 8 soil TIFFs under `upstream/Yield_GEE_SoilOrg/`

The authors' date filter selects 80 image metadata rows across 8 fields (10 each), because it accepts any interval overlapping the requested date range. That includes an interval ending on 1 Dec 2024 that begins on 21 Nov and one ending on 1 Mar 2025 that begins on 19 Feb. The actual XGBoost split code then evaluates Field1–Field7 only.

## Result

Fresh run on Python 3.12.16 and XGBoost 3.5.0:

- Mean RMSE: **0.2918 ± 0.2627 t/ha**
- Mean MAE: **0.2883 ± 0.2628 t/ha**

The paper reports XGBoost RMSE **0.288 ± 0.265 t/ha** and MAE **0.286 ± 0.265 t/ha**. The re-run is close but not identical. See `results/` for fold values, software details and comparison. These values are the fresh run in this package; `upstream/metrics_xgb.csv` is the authors' precomputed result file and is not the fresh run.

## Limitations that affect interpretation

The run follows the released code and therefore inherits its behavior. The code excludes Field8; its LST loader returns an empty mapping; soil rasters are not used; only 10 TIFF bands are read; and the held-out field is also used for early stopping. The paper's abstract says eight fields and describes nested LOFO. These differences mean this is a documented re-run of the released XGBoost baseline, not an exact reproduction of every paper detail. See `docs/P07_code_and_data_audit.md`.

## Files

- `scripts/run_p07_xgb.py`: actual runnable code
- `logs/p07_xgb_run.log`: console output for this run
- `results/team7_p07_xgb_fold_metrics.csv`: per-fold team-run metrics
- `results/team7_p07_xgb_predictions.csv`: held-out actual/predicted yield for each sample
- `results/team7_p07_xgb_run_metadata.json`: source, software, data and run details
- `results/p07_paper_vs_team.csv`: paper result beside fresh run
- `results/dataset_inventory.csv`: observed file/row counts

