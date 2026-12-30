# P07 XGBoost Experiment Log

## Run record

- Run: Team 7 fresh XGBoost baseline re-run
- Source: authors’ public repository archive, commit `8f72f8f93f043c42cf2737f2cec6abb754241a8b`
- Command (from package root): `python reproductions/P07/scripts/run_p07_xgb.py --repo upstream`
- Software recorded: Python 3.12.16, XGBoost 3.5.0
- Configuration: upstream XGBoost `BASE_PARAMS`; no hyperparameter tuning; 7 held-out fields (Field1–Field7)
- Data: supplied public repo imagery and metadata; details in `results/dataset_inventory.csv`
- Outputs: fold metrics, predictions, metadata, comparison table, plot, and console log in `results/` and `logs/`

## Run summary

- RMSE: 0.291797 ± 0.262731 t/ha (mean ± sample SD)
- MAE: 0.288305 ± 0.262800 t/ha (mean ± sample SD)
- Paper Table 1: RMSE 0.288 ± 0.265; MAE 0.286 ± 0.265 t/ha

## Notes

This is one model-family re-run, not a full reproduction. It follows the released code and inherits the implementation caveats described in `../../docs/P07_code_and_data_audit.md`. The console output for this recorded run is in `logs/p07_xgb_run.log`; machine-readable evidence is in `results/evidence/`.
