# CY-Bench Reproduction Results

## Overview

This directory contains curated experimental evidence from a limited, sample-based reproduction of the feature-engineered machine learning paradigm in the CY-Bench paper.

**Dataset:** Maize yield, Netherlands (NL).

## Experiment Configuration

- Original observations: 129
- Removed as yield outliers: 3
- Remaining observations: 126
- Forecast period: 2016–2020
- Common walk-forward test observations: 42
- Feature selection: mRMR (FCD)
- Hyperparameter optimization: 30 trials per model
- Random seed: 42 (one repetition)
- Hardware: MacBook Air M2, CPU

## Models Evaluated

1. Ridge Regression
2. Random Forest
3. LightGBM
4. XGBoost

## Evaluation Procedures

### Screening

A fixed held-out test block was used to evaluate the selected hyperparameters and feature-selection configuration.

Evidence includes model metrics, predictions, selected configurations, and data partition information.

### Expanding-window Walk-Forward Validation

Forecasts were generated for each year from 2016 through 2020 using an expanding training window.

Hyperparameters and feature-selection configuration were frozen from screening. Feature selection was refitted at each forecast origin.

All four models were evaluated on the same 42 region-year test pairs.

## Pooled Walk-Forward Results

| Metric | Ridge | Random Forest | LightGBM | XGBoost |
|---|---:|---:|---:|---:|
| MSE | 8.5116 | 5.8987 | 6.0804 | 5.7986 |
| RMSE | 2.9175 | 2.4287 | 2.4659 | 2.4080 |
| MAE | 2.3536 | 1.8838 | 2.0261 | 1.8806 |
| R² | -0.7644 | -0.2227 | -0.2604 | -0.2020 |
| MAPE | 25.14% | 19.47% | 21.24% | 19.59% |
| Pearson r | -0.2572 | -0.1321 | -0.3088 | -0.1210 |

### Interpretation

- XGBoost achieved the lowest MSE and RMSE.
- Random Forest achieved the lowest MAE and MAPE.
- All four models had negative pooled R² and negative Pearson correlation.
- Predictive performance was limited on this small test sample.

## Limitations

1. Only one crop-country combination (maize / Netherlands) was evaluated.
2. Sample data were used instead of the complete CY-Bench dataset.
3. Only 42 common region-year test observations were available.
4. Only one random seed was used.
5. Only the feature-engineered ML paradigm was evaluated.
6. Negative R² values indicate performance worse than the pooled test-set mean baseline.

## Reproduction Status

A limited sample-based reproduction of the feature-engineered machine learning paradigm was completed for four models.

This work does not constitute a full reproduction of the complete CY-Bench benchmark.