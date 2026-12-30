# P07 XGBoost baseline reproduction

## What was run

This is a fresh XGBoost baseline run using the authors' public `upstream/src/data_util.py` split and preprocessing utility and the base XGBoost parameters from `upstream/src/xgb_utils.py`. Hyperparameter tuning was disabled. The run uses seven held-out fields because the published repository explicitly skips `Field8`.

It is a **partial P07 reproduction**: one of the paper's five model families (XGBoost). It is not a full ViT-LSTM or CNN-LSTM rerun and it does not fulfill the team rubric's requirement to reproduce a second surveyed paper.

## Run command

From inside the `P07` folder, after downloading and extracting the authors' repository, run:

```bash
python scripts/run_p07_xgb.py --repo PATH_TO_AUTHORS_REPOSITORY --output results
