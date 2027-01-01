# Reproduction Commands — Paper B (CY-Bench)

## 1. Project and Code

Authors' repository: `AgML-CY-Bench-Modeling/`

The authors' modeling repository is included as a Git submodule.

## 2. Environment

- OS: macOS
- Hardware: Apple MacBook Air M2, 16 GB RAM
- Python: 3.11
- Execution device: CPU
- Random seed: 42
- Repetitions: 1
- Workers: 1

Important package versions:
- NumPy 1.26.4
- Pandas 2.3.3
- scikit-learn 1.6.1
- Optuna 4.8.0
- PyTorch 2.16.0
- feature-engine 1.9.4
- XGBoost 3.2.0
- LightGBM installed

## 3. Environment Setup

From the main project root:

```bash
cd reproduction_2/paper_B_CYBench/AgML-CY-Bench-Modeling
```

Set the Python path:

```bash
export PYTHONPATH=.
```

Limit CPU threads:

```bash
export OMP_NUM_THREADS=1
export OMP_THREAD_LIMIT=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
```

## 4. Dataset Preparation

Sample dataset: maize, Netherlands (NL).

Source: https://github.com/WUR-AI/sample_data

The sample dataset was obtained using sparse checkout:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/WUR-AI/sample_data.git cybench/data

git -C cybench/data sparse-checkout set maize/NL
```

Yield-quality assessment:

```bash
PYTHONPATH=. poetry run python data_preparation/assess_yield_quality.py directory=cybench/data 'crops=[maize]'
```

Original yield rows: 129  
Invalid yield samples filtered: 3

## 5. Experimental Configuration

- Crop: Maize
- Country: Netherlands
- Feature selection: mRMR (FCD)
- Hyperparameter optimization: Optuna TPE
- Screening trials: 30
- Random seed: 42
- Repetitions: 1
- Device: CPU

Models:
1. Ridge Regression
2. Random Forest
3. LightGBM
4. XGBoost

### Screening split

- Training: 2008–2013
- Validation: 2014–2015
- Testing: 2016–2020

### Walk-forward evaluation

Hyperparameters were frozen after screening. Models were evaluated sequentially from 2016 to 2020, expanding the training period at each forecast year.

Normalizer fit years: 2008–2015.

## 6. Experiment Logs

Final screening logs:

- `logs/screening/ridge.log`
- `logs/screening/random_forest.log`
- `logs/screening/lightgbm.log`
- `logs/screening/xgboost.log`

Final walk-forward logs:

- `logs/walk_forward/ridge.log`
- `logs/walk_forward/random_forest.log`
- `logs/walk_forward/lightgbm.log`
- `logs/walk_forward/xgboost.log`

The exact original command-line overrides should be recovered from terminal history or experiment records before attempting an exact rerun.

## 7. Results

- `results/model_comparison.csv`: pooled model comparison.
- `results/comparison.md`: interpretation.
- `results/evidence/`: selected configurations, metrics and predictions.
- `EXPERIMENT_LOG.md`: experimental notes.

Raw experiment output is retained locally in `output/` and excluded from Git tracking.

## 8. Limitations

This is a limited sample-based reproduction, not a full reproduction of the global benchmark.

- One crop-country combination.
- Sample dataset rather than the complete benchmark.
- Four feature-engineered ML models only.
- One random seed and one repetition.
- 42 common region-year observations in the pooled walk-forward comparison.