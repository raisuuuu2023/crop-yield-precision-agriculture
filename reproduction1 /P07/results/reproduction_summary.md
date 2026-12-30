# P07 XGBoost baseline result

## Paper vs fresh re-run

| Result | Paper Table 1 | Fresh run in this package |
|---|---:|---:|
| RMSE (t/ha), mean ± SD | 0.288 ± 0.265 | 0.2918 ± 0.2627 |
| MAE (t/ha), mean ± SD | 0.286 ± 0.265 | 0.2883 ± 0.2628 |
| Evaluated held-out fields | Paper describes 8 fields; methods mention 7 folds | Field1–Field7 (7 folds), following released code |
| XGBoost version | Paper/repo does not pin an exact version | 3.5.0 |

The fresh means are close to the reported numbers but not identical. The upstream repository's precomputed `metrics_xgb.csv` has means RMSE 0.287949 and MAE 0.286156. The repository does not pin dependency versions, and the implementation caveats in the audit affect reproducibility. We cannot attribute the small difference to one cause with the available evidence.

## Fold-wise fresh results

See `team7_p07_xgb_fold_metrics.csv`. `team7_p07_xgb_predictions.csv` contains the held-out field, target and prediction for each evaluated patch. `team7_p07_xgb_run_metadata.json` records the software, dataset and exact run settings.

## Suitable wording for the survey

“Using the released code's data-splitting path and XGBoost base parameters without hyperparameter tuning, our fresh run obtained RMSE 0.2918 ± 0.2627 t/ha and MAE 0.2883 ± 0.2628 t/ha over seven held-out fields. The paper reports 0.288 ± 0.265 and 0.286 ± 0.265 respectively. We document that the released implementation excludes Field8, does not feed LST/SOC into the model, and uses the held-out field for early stopping; therefore the run is a documented re-run of the released baseline, not an exact recreation of every paper detail.”
