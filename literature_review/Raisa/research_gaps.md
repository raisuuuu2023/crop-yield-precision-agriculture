# Research Gaps and Future Directions

> **Evidence discipline:** The gaps below are synthesis hypotheses
> grounded in the papers and project notes recovered so far. They should
> be checked against the complete 25--30-paper bibliography before being
> described as gaps across the entire field. A gap is not established
> merely because one dataset or paper lacks a feature.

## Gap 1 --- Limited transferability across regions and agricultural systems

**Evidence from the reviewed papers** - **CY-Bench (P08)** was designed
around sub-national maize and wheat yield forecasting across many
countries, making cross-region variation and standardized evaluation
central concerns. - **CropNet** provides large-scale US county-level
data. Its geographic focus means performance on other countries and
agricultural systems must be separately established. - **P17** focuses
on Aman rice in Bangladesh, a different crop and production context from
the maize/wheat benchmark studies.

**Why it matters:** Models can learn relationships specific to local
climate, soil, crop calendars, management practices and yield-reporting
systems. Strong performance in one region does not guarantee reliable
predictions elsewhere.

**Future direction:** Evaluate geographic transfer explicitly using
leave-one-region-out or cross-country tests. Investigate domain
adaptation, transfer learning and calibration with a small amount of
local data.

## Gap 2 --- Incomplete and inconsistent integration of environmental modalities

**Evidence from the reviewed papers** - **CY-Bench** combines weather,
soil moisture, static soil properties and remote-sensing vegetation
indicators. - **CropNet** combines weather and satellite-derived
information, but the reviewed comparison notes no dedicated
soil-property modality. - **FARM** explores fine-tuning geospatial
foundation models for intra-field regression, representing a different
route to extracting information from geospatial imagery.

**Why it matters:** Weather, soil and vegetation describe related but
distinct processes. Studies use different combinations, spatial
resolutions and time windows, making it difficult to identify which
modalities add predictive value.

**Future direction:** Conduct controlled modality ablations:
weather-only, weather+soil, weather+remote sensing, and all modalities
together. Align spatial and temporal resolution and report the marginal
improvement from each data source.

## Gap 3 --- Robustness under unseen years and extreme growing seasons

**Evidence from the reviewed papers** - **CY-Bench** emphasizes
benchmark evaluation across years and regions, rather than relying only
on a single random split. - The **VITA** annotation notes highlight the
importance of yield deviations from historical trends and the challenge
of unusual/extreme years. - The team's **P08 Netherlands-maize
walk-forward reproduction** produced negative R² values for the reported
local experiments. This is reproduction evidence, not a result from the
CY-Bench paper; it illustrates how difficult future-year prediction can
be in a limited regional setting.

**Why it matters:** Models may perform well under familiar conditions
but fail during drought, excess rainfall, heat stress or other unusual
seasons.

**Future direction:** Use chronological holdouts and walk-forward
validation. Report performance separately for normal and extreme years,
test anomaly prediction, and quantify degradation under distribution
shift.

## Gap 4 --- Uncertainty and interpretability are not consistently reflected by point-error metrics

**Evidence from the reviewed materials** - The broader crop-yield review
material identifies uncertainty estimation and interpretability as
important needs. - Advanced approaches such as **FARM** and the
**retrieval-augmented multi-scale framework** increase modelling
sophistication, making it important to communicate why predictions are
made and when they may be unreliable. - Conventional reporting based
only on RMSE, MAE or R² does not communicate prediction confidence.

**Why it matters:** Agricultural decisions involve risk. A point
estimate without a measure of uncertainty can be misleading when data
are sparse or conditions are outside the training distribution.

**Future direction:** Explore prediction intervals, quantile regression,
ensembles or Bayesian approaches. Evaluate interval coverage and width,
and combine these with explainability methods such as feature
attribution.

## Gap 5 --- Mismatch between data scale, target scale and ground-truth quality

**Evidence from the reviewed papers** - **CY-Bench** works with
sub-national administrative yield statistics and predictors at different
spatial resolutions. - The reviewed **Bangladesh Boro rice mapping
study** uses BBS district-level yields and separate crop-cut
observations from selected districts for validation. - **CropNet**
operates at county scale, while **FARM** targets intra-field regression.

**Why it matters:** Administrative averages, county yields, satellite
pixels and field measurements represent different spatial units.
Aggregation, mixed pixels, incomplete crop masks and noisy yield
statistics can introduce bias.

**Future direction:** Develop scale-aware evaluation, improve crop-area
masks and yield-label quality, and validate predictions at multiple
spatial levels using independent field measurements where possible.

## 6. Team-identified potential gap (bonus)

### Do additional soil and satellite features consistently improve future-year prediction in data-limited regions?

This is a **proposed gap identified by the team**, not a claim that no
previous paper has studied multimodal fusion.

**Reasoning from the comparison** - CY-Bench makes weather, soil and
remote-sensing information available together. - CropNet demonstrates
multimodal learning but has a different geographic and data
configuration. - P17 provides a Bangladesh rice context, but the
reviewed reproduction uses a public substitute dataset and should not be
treated as a full replication of the original study. - The reviewed
studies use different validation designs, so a direct claim that one
modality is universally better is not justified.

**Proposed experiment** 1. Train a weather-only baseline. 2. Add soil
variables. 3. Add remote-sensing variables. 4. Combine weather, soil and
remote sensing. 5. Evaluate all variants on the same chronological
holdout or walk-forward splits. 6. Compare RMSE, MAE and R², and report
performance across normal and extreme years.

**Research question:** *Under temporally independent evaluation, how
much do soil and satellite-derived features improve crop-yield
prediction over weather-only models in data-limited agricultural
settings?*

**Why this is useful:** It turns a broad interest in multimodal fusion
into a testable question with controlled comparisons.

## 7. Summary of future research priorities

  --------------------------------------------------------------------------------------
  Priority                Research direction              Suggested evaluation
  ----------------------- ------------------------------- ------------------------------
  High                    Cross-region generalization     Leave-one-region/country-out

  High                    Weather--soil--remote-sensing   Controlled modality ablation
                          fusion                          

  High                    Extreme-year robustness         Chronological and event-based
                                                          testing

  Medium                  Prediction uncertainty          Interval coverage and interval
                                                          width

  Medium                  Spatial-scale and label quality Field-to-region validation

  Team proposal           Value of extra modalities for   Matched walk-forward
                          future-year prediction          experiments
  --------------------------------------------------------------------------------------

## 8. Caution before final submission

For each gap, cite at least two or three reviewed papers in the final
report. Check whether other papers in the full bibliography already
address the proposed issue. If they do, refine the gap to a narrower
unresolved question rather than claiming it is unexplored.
