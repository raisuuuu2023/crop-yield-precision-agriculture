# Paper B: CY-Bench Crop Yield Forecasting Reproduction

## 1. Paper Information

**Title:** Benchmarking the State of AI for Crop Yield Forecasting:
A Global Assessment Across Modeling Paradigms

**Repository:** [AgML-CY-Bench-Modeling](https://github.com/WUR-AI/AgML-CY-Bench-Modeling)

This reproduction investigates the feature-engineered machine learning
paradigm described in the paper.

## 2. Reproduction Scope

This is a limited sample-based reproduction, not a full reproduction
of the global CY-Bench benchmark.

| Setting | Our experiment |
|---|---|
| Crop | Maize |
| Country | Netherlands (NL) |
| Dataset | CY-Bench sample data |
| Models | Ridge, Random Forest, LightGBM, XGBoost |
| Feature selection | mRMR (FCD) |
| Evaluation | Screening and walk-forward |
| Random seed | 42 |
| Repetitions | 1 |
| Common walk-forward test observations | 42 |

## 3. Repository Contents

- `AgML-CY-Bench-Modeling/`: authors' modeling code, maintained as a Git submodule.
- `EXPERIMENT_LOG.md`: experiment configuration, execution notes and results.
- `logs/screening/`: final screening logs for the four models.
- `logs/walk_forward/`: final walk-forward logs for the four models.
- `results/evidence/`: selected configuration files, metrics and predictions.
- `results/model_comparison.csv`: pooled walk-forward model comparison.
- `results/comparison.md`: interpretation of the model results.
- `output/`: raw experiment output, kept locally and excluded from Git.

## 4. Experimental Methodology

### 4.1 Data

The experiments use the sample maize dataset for the Netherlands.
The original yield data contains 129 rows. Three invalid yield samples
were excluded by the configured yield-quality filtering.

The evaluation covers 2016–2020.

### 4.2 Feature Engineering

The authors' feature-engineering pipeline was used, including:

- Weather variables and derived growing-degree-day features.
- Cumulative precipitation and climatic water balance.
- NDVI and fPAR vegetation indicators.
- Soil moisture variables.
- Static soil and geographic features.
- 30-day growing-season windows anchored to the end of the season.

### 4.3 Feature Selection and Models

mRMR feature selection using the FCD method was used.
The four evaluated models were:

1. Ridge Regression
2. Random Forest
3. LightGBM
4. XGBoost

### 4.4 Screening

A temporal screening split was used:

- Training: 2008–2013
- Validation: 2014–2015
- Testing: 2016–2020

Thirty Optuna trials were run for model and feature-selection
hyperparameter tuning.

### 4.5 Walk-Forward Evaluation

The selected hyperparameters were frozen after screening.
Models were evaluated sequentially over 2016–2020, expanding the
training period as each forecast year advanced.

One random seed and one repetition were used in this resource-limited
reproduction.

## 5. Results

The pooled walk-forward results are based on 42 common region-year
observations. See:

- `results/model_comparison.csv`
- `results/comparison.md`

XGBoost achieved the lowest MSE and RMSE among the four models.
Random Forest achieved the lowest MAE and MAPE.

All four models produced negative pooled R² and negative Pearson
correlation values. Therefore, the experiments do not demonstrate
strong predictive performance on this sample.

## 6. Limitations and Differences from the Paper

- Only one crop-country combination was evaluated.
- The sample dataset was used instead of the complete CY-Bench dataset.
- Only the feature-engineered machine learning paradigm was reproduced.
- Four models were tested; other modeling paradigms were not reproduced.
- One random seed and one repetition were used.
- The walk-forward comparison contains 42 common observations.
- The results should not be interpreted as a reproduction of the
  paper's global benchmark results.

These constraints should be considered when comparing our results
with the original paper.

## 7. Reproducibility

The authors' code is included as a Git submodule.
The selected experiment logs and evidence are retained in this directory.

The exact commands, environment details, and execution notes should be
documented in `EXPERIMENT_LOG.md`.

## 8. Reproduction Status

**Completed:** Limited sample-based reproduction of four
feature-engineered machine learning models.

**Not completed:** Full global benchmark reproduction or reproduction
of all modeling paradigms in the paper.
