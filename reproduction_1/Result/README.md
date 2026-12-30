# P07 Reproduction Results

This directory contains locally generated outputs from the P07 partial reproduction.

- `per_field_metrics.csv`: RMSE, MAE, inference time, sample counts, and best XGBoost iteration for each held-out field.
- `pooled_metrics.csv`: pooled patch/date metrics across seven held-out fields.
- `predictions.csv`: true and predicted yield for each held-out patch/date row.
- `run_config.json`: data, feature, fold, and model configuration.
- `run.log`: timestamped execution log.

The public code's early stopping uses each held-out field as validation data. See the parent `EXPERIMENT_LOG.md` for this caveat and the difference between published and rerun linear results.
