# CY-Bench Modeling Paper — Reproduction Log

**Paper:** Kallenberg et al. (2026), Benchmarking the State of AI for Crop Yield Forecasting: A Global Assessment Across Modeling Paradigms

**Date:** 29 December 2026

## 1. Reproduction scope

- Modeling paradigm: Feature-engineered machine learning
- Crop: Maize
- Country: Netherlands (NL)
- Model: Ridge Regression
- Feature selection: mRMR (FCD)
- Validation: Screening followed by walk-forward forecasting
- Device: CPU
- Repetitions: 1
- Dataset: Authors' sample dataset (maize/NL)

This is a partial reproduction on one crop-country sample, not a reproduction of the full global benchmark.

## 2. Data preparation

- Yield observations: 129
- Administrative regions: 12
- Years: 2008–2020
- Samples removed by yield-quality filter: 3
- Usable yield observations after filtering: 126
- Quality filter: flag_yield_outlier

## 3. Screening experiment

- Training years: 2008–2013
- Validation years: 2014–2015
- Held-out test years: 2016–2020
- Hyperparameter optimization: Optuna TPE
- Number of trials: 30

Best configuration:
- Ridge alpha: 1.6773134366153961
- mRMR k: 10
- Validation MSE: 3.0019496972650317

Held-out screening test results:
- MSE: 8.6385
- NRMSE: 0.2666 (approximately)
- MAPE: 0.2492
- R²: -0.7907
- Region-year correlation: -0.06

## 4. Walk-forward experiment

The selected hyperparameters were frozen from screening. The model was refitted at each forecast origin using an expanding training window.

| Forecast year | Training years | Test samples | MSE | R² | NRMSE | MAPE |
|---|---|---:|---:|---:|---:|---:|
| 2016 | 2008–2015 | 8 | 12.1681 | -2.0027 | 0.3077 | 0.2761 |
| 2017 | 2008–2016 | 7 | 4.8444 | -3.8484 | 0.1702 | 0.1509 |
| 2018 | 2008–2017 | 9 | 6.5961 | -3.3974 | 0.2675 | 0.2539 |
| 2019 | 2008–2018 | 10 | 8.2288 | -0.4299 | 0.2610 | 0.2710 |
| 2020 | 2008–2019 | 8 | 10.5730 | -0.8070 | 0.3042 | 0.2874 |

### Pooled walk-forward metrics

Calculated by concatenating all 42 yearly predictions:

- Total predictions: 42
- MSE: 8.5116
- RMSE: 2.9175
- MAE: 2.3536
- R²: -0.7644
- MAPE: 25.14%
- Pearson correlation: -0.2572

## 5. Interpretation and limitations

- The pooled R² is negative, indicating that predictions perform worse than a test-set mean baseline.
- All five yearly R² values are negative.
- The test set is very small, with only 7–10 regional observations per year.
- Results should not be generalized to other crops or countries.
- Temporal and anomaly correlations are unavailable in individual yearly reports because each split contains only one forecast year.
- The normalizer was fitted using the screening training and validation years (2008–2015) and remained fixed during walk-forward evaluation.
- Only one repetition was performed.

## 6. Output locations

Screening:
`output/maize_NL_ridge_screening_mrmr/`

Walk-forward:
`output/maize_NL_ridge_walkforward_mrmr/`

## 7. Reproduction status

Feature-engineered Ridge baseline: completed on the available maize/NL sample data.

Full benchmark reproduction: not completed.

---

## 4. Random Forest — Feature-Engineered ML

### Screening experiment

- Dataset: maize, Netherlands (NL)
- Validation: screening
- Feature selection: mRMR (FCD)
- Hyperparameter optimization: Bayesian TPE, 30 trials
- Quality filtering: removed 3 of 129 samples (`flag_yield_outlier`)
- Training years: 2008–2013
- Validation years: 2014–2015
- Held-out test years: 2016–2020
- Training samples for final screening model: 84

Best trial: 28

Best hyperparameters:
- n_estimators: 450
- max_depth: 18
- min_samples_split: 3
- min_samples_leaf: 1
- max_features: 0.5
- max_samples: 0.9
- mRMR k: 60

Screening test metrics:
- MSE: 7.5562
- R²: -0.5663
- NRMSE: approximately 0.2494
- MAPE: 24.13%

### Walk-forward experiment

- Frozen hyperparameters and feature-selection configuration from screening.
- mRMR feature selection refitted at each forecast origin with k=60.
- Training window expanded annually.
- Forecast years: 2016–2020.
- Total predictions: 42.
- Same 42 region-year test pairs as Ridge.

Per-year metrics:

| Year | Training samples | MSE | R² | NRMSE | MAPE |
|---|---:|---:|---:|---:|---:|
| 2016 | 84 | 7.7873 | -0.9217 | 0.2461 | 23.73% |
| 2017 | 92 | 3.4768 | -2.4797 | 0.1442 | 11.26% |
| 2018 | 99 | 4.4383 | -1.9589 | 0.2195 | 20.20% |
| 2019 | 108 | 5.1543 | 0.1044 | 0.2066 | 16.01% |
| 2020 | 118 | 8.7027 | -0.4874 | 0.2760 | 25.89% |

Pooled walk-forward metrics (all 42 predictions):

- MSE: 5.8987
- RMSE: 2.4287
- MAE: 1.8838
- R²: -0.2227
- MAPE: 19.47%
- Pearson r: -0.1321

### Ridge vs Random Forest — common test sample

Both models were evaluated on the same 42 region-year pairs.

| Metric | Ridge | Random Forest |
|---|---:|---:|
| MSE | 8.5116 | 5.8987 |
| RMSE | 2.9175 | 2.4287 |
| MAE | 2.3536 | 1.8838 |
| R² | -0.7644 | -0.2227 |
| MAPE | 25.14% | 19.47% |

Random Forest performed better than Ridge on all listed error metrics and had a less negative R². However, both models had negative pooled R², so predictive performance remains limited on this small sample.


---

# Four-Model Feature-Engineered ML Comparison
Date: 2026-12-29

## Experiment scope
- Dataset: CY-Bench sample data, maize / Netherlands.
- Yield observations: 129 original rows; 3 removed using flag_yield_outlier.
- Forecast period: 2016–2020.
- Common test observations: 42 region-year samples.
- Temporal approach: screening followed by expanding-window walk-forward validation.
- Feature selection: mRMR (FCD).
- Hyperparameter optimization: Bayesian optimization, 30 trials per model.
- Random seed: 42 (one repetition).
- Hardware: MacBook Air M2, CPU, single worker.

## Screening results

| Model | Best validation MSE | Test MSE | Test R2 | Test MAPE |
|---|---:|---:|---:|---:|
| Ridge | 3.0019 | 8.6385 | -0.7907 | 24.92% |
| Random Forest | 2.8935 | 7.5562 | -0.5663 | 24.13% |
| LightGBM | Not recorded | 6.8107 | -0.4118 | 23.17% |
| XGBoost | 2.8352 | 6.6063 | -0.3694 | 22.41% |

Note: Screening results use the fixed held-out test block. They are distinct from walk-forward results.

## Pooled walk-forward results

All models generated 42 predictions over 2016–2020.

| Metric | Ridge | Random Forest | LightGBM | XGBoost |
|---|---:|---:|---:|---:|
| MSE | 8.5116 | 5.8987 | 6.0804 | 5.7986 |
| RMSE | 2.9175 | 2.4287 | 2.4659 | 2.4080 |
| MAE | 2.3536 | 1.8838 | 2.0261 | 1.8806 |
| R2 | -0.7644 | -0.2227 | -0.2604 | -0.2020 |
| MAPE | 25.14% | 19.47% | 21.24% | 19.59% |
| Pearson r | -0.2572 | -0.1321 | -0.3088 | -0.1210 |

## Interpretation
- XGBoost achieved the lowest MSE and RMSE and the highest (least negative) R2 and Pearson correlation.
- Random Forest achieved the lowest MAE and MAPE.
- Ridge had the weakest overall error metrics.
- All four models produced negative pooled R2 and negative Pearson correlation. None demonstrated reliable predictive performance on this small test sample.
- The results are exploratory and should not be generalized to the full CY-Bench benchmark.

## Limitations
1. Only one crop-country combination (maize / Netherlands) was evaluated.
2. Only sample data were used, not the complete CY-Bench dataset.
3. Only 42 common region-year test observations were available.
4. Only one random seed (42) was used, rather than the paper's five-seed protocol for trainable models.
5. Results represent the feature-engineered ML paradigm only, not all five modeling paradigms in the paper.
6. Negative R2 values indicate performance worse than the pooled test-set mean baseline.

## Reproduction status
Completed:
- Sample dataset preparation and quality filtering.
- Ridge screening and walk-forward validation.
- Random Forest screening and walk-forward validation.
- LightGBM screening and walk-forward validation.
- XGBoost screening and walk-forward validation.
- Common-sample comparison across all four models.

Status: Limited sample-based reproduction of the feature-engineered ML paradigm completed. Full benchmark reproduction not attempted.
