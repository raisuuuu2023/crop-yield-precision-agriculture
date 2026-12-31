# Datasets and evaluation metrics: P02, P07, P19

## P02 — Review across prior studies

P02 is a review, not a new experiment, so it does not introduce one dataset or one score. It discusses crop-yield studies using field sensors, satellite imagery, aerial photography/UAVs, and other remote-sensing inputs. The reviewed literature uses measures including RMSE, MSE, MAE, and MAPE. Scores from different studies should not be ranked directly unless their target, units, data split, and evaluation protocol match.

## P07 — Malawi maize yield

- **Data:** Sentinel-2 time-series and field-yield labels from eight rain-fed maize fields in Zomba District, Malawi (about 0.2–0.9 ha per field).
- **Sources/files:** authors’ public repository; field image metadata and TIFF imagery, with temperature and soil files also present. The team run used the released code path; it did not use LST or soil features.
- **Evaluation:** field-wise LOFO is described by the paper. The team rerun follows the released split code and evaluates Field1–Field7 because Field8 is skipped.
- **Metrics:** RMSE and MAE in tonnes per hectare; paper also reports inference time per patch. Lower RMSE/MAE means lower prediction error.
- **Paper XGBoost:** RMSE 0.288 ± 0.265; MAE 0.286 ± 0.265 t/ha. **Team rerun:** RMSE 0.2918 ± 0.2627; MAE 0.2883 ± 0.2628 t/ha.

## P19 — Bangladesh crop production

- **Data:** 7,000 records for Aus rice, Aman rice, Boro rice, potato, and wheat, covering 1969–2021, compiled from BMD, BADC, BRRI, and BBS. The paper says the source data are not publicly available.
- **Preparation reported:** data integration, mean imputation for missing numeric values, cleaning/format correction, min–max normalization, and an 80/20 train/test split.
- **Metrics:** MAE, MSE, RMSE, and R²; the study also applies a Diebold–Mariano test to compare prediction losses.
- **Annotated Aman result:** KRR MAE 0.709, MSE 0.921, RMSE 0.959, and R² 0.900 on the paper’s scale. These are not directly comparable to P07 t/ha errors.

## Cross-paper comparison rule

P02 synthesizes different studies, P07 predicts plot-level maize yield from satellite time-series, and P19 predicts Bangladesh crop-production records and recommends crops. Their datasets, targets, scales, and validation designs differ. Compare P07’s paper XGBoost result with the team’s P07 rerun; do not rank P02/P07/P19 by raw metric values.
