# P07 — Reproduction Log

## 1. Scope

- **Paper:** Jere and Munthali, “Transformer-LSTM Improve Maize-Yield Estimation in Smallholder Fields of Malawi” (2026).
- **Reproduction type:** partial reproduction of the tabular baselines, following the field-wise evaluation setup.
- **Models run:** (1) ordinary least-squares linear regression on the five vegetation indices described in the paper, (2) the repository's PyTorch linear routine, and (3) XGBoost using the public code's default settings.
- **Models not rerun:** CNN-LSTM, frozen ViT, and ViT-LSTM. This run does not claim to reproduce the paper's best-performing model.
- **Device:** CPU.
- **Random seed:** 42.
- **Data/code revision:** `8f72f8f93f043c42cf2737f2cec6abb754241a8b` of `jahnical/yield-pred-models-comp`.

## 2. Data and preprocessing

The public repository provides 8 field labels and Sentinel-2 GeoTIFFs. The same time window stated in the paper was used: 1 December 2024 through 28 February 2025. The preprocessing follows the public `src/data_util.py` path: Sentinel-2 bands 2–11, 32×32 pixel patches, 16 pixel stride, and a minimum 60% non-zero pixel share. For each patch, the run calculates 10 band means and NDVI, EVI, NDWI, MSI, and RE-NDVI. The paper-described LR-Indices model uses the five indices only.

The public data helper has an unconditional early return in `_load_field_temps`, so its temperature feature is always zero. The reproduction preserves that behavior for the repository-code models and records it in `results/run_config.json`.

The public `main.py` leaves Field8 out of the test-fold loop. The run therefore evaluates Field1–Field7 and keeps Field8 in the training data for those folds, matching the seven folds described in the paper. Total held-out patch/date rows: 266.

## 3. Model settings

- **LR-Indices OLS:** ordinary least squares on the five vegetation indices.
- **Repository linear routine:** PyTorch linear layer, AdamW, learning rate 0.001, maximum 200 epochs, validation early stopping patience 25. It uses the repository's 15 band/index features plus its zero temperature column.
- **XGBoost:** squared-error objective, histogram tree method, learning rate 0.05, max depth 6, subsample 0.8, column sample 0.8, up to 800 rounds, early stopping patience 80, one CPU thread.
- **Fold logic:** leave one field out for each of Fields 1–7.

## 4. Results

Mean ± sample standard deviation across the seven field folds:

| Model | Paper RMSE | Reproduction RMSE | Paper MAE | Reproduction MAE | Reproduction inference ms/sample |
|---|---:|---:|---:|---:|---:|
| LR-Indices / linear | 0.223 ± 0.144 | 0.4446 ± 0.2245 | 0.202 ± 0.145 | 0.4107 ± 0.2419 | 0.0084 ± 0.0077 |
| XGBoost | 0.288 ± 0.265 | 0.2905 ± 0.2620 | 0.286 ± 0.265 | 0.2887 ± 0.2629 | 0.0206 ± 0.0143 |
| Repository PyTorch linear diagnostic | — | 0.4917 ± 0.3523 | — | 0.4810 ± 0.3612 | 0.0033 ± 0.0054 |

The XGBoost error averages are close to the paper's Table 1 values. The five-index OLS rerun is higher than the published linear baseline. The repository's supplied `metrics_linear.csv` contains values matching the paper table, but rerunning its public linear routine in this environment did not recover those values. This is recorded as an unresolved reproducibility gap rather than a successful match.

Pooled metrics over all 266 patch/date predictions:

| Model | RMSE | MAE | R² |
|---|---:|---:|---:|
| LR-Indices OLS | 0.5511 | 0.4847 | -1.4989 |
| Repository PyTorch linear routine | 0.6515 | 0.5401 | -2.4922 |
| XGBoost | 0.4536 | 0.3763 | -0.6927 |

Per-fold R² is not reported: every patch from one held-out field has the same assigned field yield, so the within-fold target variance is zero. The pooled R² combines multiple fields and is provided only as a patch-weighted summary.

## 5. Interpretation and limitations

1. XGBoost approximately matches the reported fold-average error, but this is only a partial reproduction of one model family.
2. The LR-Indices result does not match the reported result. The paper describes ordinary least squares over five indices, while the public repository's `linear` routine is a learned PyTorch linear layer on the band/index feature vector. The output CSV committed in the public repository matches the paper table, but the current public routine did not reproduce that row in this rerun.
3. Both the public linear and XGBoost code use the held-out field as the validation data for early stopping. That means the field used for final testing also influences training duration; the resulting test metrics are not fully independent.
4. Field8 is never a held-out test fold in the public code; it is included in training for all seven evaluated folds.
5. Temperature is not actually loaded by the public helper because it returns an empty mapping unconditionally.
6. Patch/date rows repeat the same field-level yield label. They are not 266 independent field observations.
7. CNN-LSTM, frozen ViT, and ViT-LSTM were not rerun, so this run cannot verify the paper's reported 0.022 t ha⁻¹ ViT-LSTM RMSE or its timing claim.
8. Hardware and package versions differ from the paper's reported setup. See `results/run_config.json` and `results/run.log`.

## 6. Files

- `reproduce_p07.py`: preprocessing and model runner.
- `results/per_field_metrics.csv`: metrics for each field and model.
- `results/pooled_metrics.csv`: patch-weighted pooled metrics.
- `results/predictions.csv`: held-out predictions.
- `results/run_config.json`: settings and source notes.
- `results/run.log`: run output.

## 7. Status

**Partial reproduction completed:** public data loaded; seven field folds run; LR-Indices OLS, public-code linear, and XGBoost compared. The XGBoost averages are close to Table 1; the linear result has an unresolved gap. Deep models not rerun.
