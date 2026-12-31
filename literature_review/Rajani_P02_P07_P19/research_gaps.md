# Research gaps and future directions from P02, P07, and P19

## Gap 1 — Generalization across regions, seasons, and field sizes

P07 evaluates only eight smallholder maize fields in one district in Malawi, so it is not enough to establish performance across seasons or other regions. P02 identifies geographic limitations and transferability as broader challenges. P19 covers five crops in Bangladesh, but its data and setting still do not establish transfer to other countries or farming systems.

**Future direction:** evaluate models on independent regions, years, field sizes, and crop types, with a clear external test set.

## Gap 2 — Reproducible data and evaluation

P19’s source data are not publicly available, limiting independent reproduction. P07 provides code and data, but the released implementation differs from parts of the paper description: it skips Field8, does not pass LST/soil into the model through the inspected utility, and uses the held-out field for early stopping in the team rerun. P02 also discusses data-access and data-fusion challenges.

**Future direction:** publish reusable data or lawful access procedures, pin software versions, provide complete preprocessing instructions, and keep the final test data out of model selection.

## Gap 3 — From model accuracy to usable decisions

P07 shows an accuracy/speed trade-off: ViT-LSTM has the lowest reported error but is slower than CNN-LSTM. P19’s crop recommendation depends on expert-defined thresholds and technical input. P02 highlights interpretability, accessibility, and energy cost.

**Future direction:** report accuracy together with latency, computing/energy needs, uncertainty, and how the output changes a real farming decision. Validate thresholds with local agricultural experts and farmers.

## Team-synthesized gap

Across these three papers, yield estimation and crop recommendation are evaluated separately or under different protocols. A useful next benchmark could connect openly documented data, strict spatial/temporal holdouts, calibrated uncertainty, inference cost, and an expert-validated recommendation outcome in one reproducible evaluation. This is a synthesis from comparing the papers, not a claim that any one paper proposed that exact benchmark.
