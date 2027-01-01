# Model Comparison — CY-Bench Reproduction

## Experimental scope

Four feature-engineered machine learning models were evaluated using the CY-Bench sample dataset for maize in the Netherlands (NL).

The comparison uses 42 common region-year test observations from the 2016–2020 walk-forward evaluation. All models use the same observations and actual target values.

Models:
- Ridge Regression
- Random Forest
- LightGBM
- XGBoost

The reported values are pooled walk-forward metrics, not screening metrics.

## Results

| Model | MSE | RMSE | MAE | R² | MAPE | Pearson r |
|---|---:|---:|---:|---:|---:|---:|
| Ridge | 8.5116 | 2.9175 | 2.3536 | -0.7644 | 25.14% | -0.2572 |
| Random Forest | 5.8987 | 2.4287 | 1.8838 | -0.2227 | 19.47% | -0.1321 |
| LightGBM | 6.0804 | 2.4659 | 2.0261 | -0.2604 | 21.24% | -0.3088 |
| XGBoost | 5.7986 | 2.4080 | 1.8806 | -0.2020 | 19.59% | -0.1210 |

See `paper_vs_team.csv` for the machine-readable results.

## Interpretation

- XGBoost achieved the lowest MSE (5.7986) and RMSE (2.4080), and the highest R² (-0.2020) among the four models.
- Random Forest achieved the lowest MAE (1.8838) and MAPE (19.47%).
- LightGBM did not outperform XGBoost or Random Forest on the pooled error metrics.
- Ridge Regression had the weakest overall performance, with the highest RMSE and most negative R².
- All four models produced negative pooled R² values and negative Pearson correlations. Therefore, none demonstrated reliable predictive skill on this small evaluation sample.

## Important limitations

1. This is a limited sample-based reproduction, not a full reproduction of the CY-Bench benchmark.
2. Only one crop-country combination (maize, Netherlands) was evaluated.
3. The comparison contains 42 common region-year observations.
4. One random seed (42) and one repetition were used.
5. Only the feature-engineered machine learning paradigm was reproduced, using four models.
6. The results should not be generalized to other countries, crops, or modeling paradigms.

## Conclusion

Among the tested models, XGBoost performed best in terms of MSE, RMSE, and R², while Random Forest achieved the lowest MAE and MAPE. However, all models had negative R² and Pearson correlation values. The experiment therefore provides a limited implementation-level reproduction of the feature-engineered ML workflow, but does not establish strong crop-yield forecasting performance.
