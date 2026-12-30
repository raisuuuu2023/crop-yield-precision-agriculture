# P07 Partial Reproduction

This folder follows the evidence and experiment-log layout used for Reproduction 2 in the team repository. It reruns P07's field-level setup on the public author data and compares the two tabular baselines that can be run on CPU: LR-Indices and XGBoost. The CNN-LSTM, frozen ViT, and ViT-LSTM experiments are not rerun here.

## Run it

1. Clone the author repository:

   ```bash
   git clone https://github.com/jahnical/yield-pred-models-comp.git
   ```

2. Install the packages listed in `requirements.txt`. Install CPU PyTorch if needed with `pip install torch --index-url https://download.pytorch.org/whl/cpu`.
3. Run:

   ```bash
   python reproduce_p07.py \
     --data-root yield-pred-models-comp \
     --output-dir results
   ```

The script writes per-field metrics, pooled predictions, a run configuration, and `results/run.log`.

## Main outcome

XGBoost's mean fold RMSE and MAE are close to the values printed in P07 Table 1. The LR-Indices implementation described in the paper does not reproduce the reported linear baseline. The repository's PyTorch linear routine also differs from the paper table on this rerun. See `EXPERIMENT_LOG.md` for the measured numbers and implementation caveats.

## Data and code source

- Paper/code/data: <https://github.com/jahnical/yield-pred-models-comp>
- Checked-out source revision: `8f72f8f93f043c42cf2737f2cec6abb754241a8b`
- Paper DOI: <https://doi.org/10.5194/isprs-archives-XLVIII-4-W20-2025-33-2026>
