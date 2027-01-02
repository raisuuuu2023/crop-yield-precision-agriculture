# Crop Yield Prediction and Precision Agriculture: A Literature Survey and Reproduction Study

## Overview

This project explores recent research in **Crop Yield Prediction and Precision Agriculture**, focusing on machine learning, deep learning, multimodal agricultural data, remote sensing, and climate-aware forecasting.

The study reviews peer-reviewed research published between **2023 and 2026**, identifies major research trends, compares existing approaches, investigates public datasets and evaluation metrics, and examines open research challenges.

In addition to the literature survey, the project includes reproduction experiments based on two selected research papers to investigate their methodologies and evaluate their reported approaches through practical implementation.

## Objectives

- Review 25–30 recent peer-reviewed research papers published between 2023 and 2026.
- Organize the literature into a structured taxonomy based on prediction tasks, input data, and methodological approaches.
- Compare existing studies in terms of datasets, methods, evaluation metrics, and reported results.
- Examine commonly used agricultural datasets and evaluation practices.
- Identify research gaps and potential future directions.
- Reproduce the methodologies of two selected research papers.
- Document experimental configurations, results, and training logs for reproducibility.

## Project Structure

```text
crop-yield-prediction/
│
├── literature_review/
│   ├── annotated_paper_list.xlsx
│   ├── comparative_analysis.csv
│   ├── taxonomy.md
│   ├── crop_yield_taxonomy_tree.png
│   ├── datasets_and_metrics.md
│   ├── research_gaps.md
│   │
│   └── annotated_pdfs/
│
├── reproduction_1/
│   └── paper_A/
│       ├── README.md
│       ├── code/
│       ├── data/
│       ├── results/
│       └── logs/
│
├── reproduction_2/
│   └── paper_B_CYBench/
│       ├── README.md
│       ├── code/
│       ├── data/
│       ├── results/
│       ├── logs/
│       └── REPRODUCTION_COMMANDS.md
│
├── presentation/
│   └── survey_presentation.pptx
│
└── README.md
```

*The structure may evolve as the project develops.*

## Literature Survey

The literature review covers recent developments in crop yield prediction and precision agriculture.

### Research Areas

The selected studies are examined across several research dimensions:

1. **Traditional Machine Learning:** Regression, Random Forest, ensemble learning, and gradient boosting.
2. **Deep Learning:** Neural networks and other data-driven predictive architectures.
3. **Remote Sensing-Based Prediction:** Satellite imagery, vegetation indices, and spatial agricultural information.
4. **Multimodal Learning:** Integration of weather, soil, satellite, and other agricultural data.
5. **Climate-Aware Prediction:** Climate variability, climate robustness, and generalizable yield forecasting.
6. **Interpretable and Hybrid Models:** Explainable machine learning and optimization-based approaches.

### Literature Review Components

| Component | Description |
|---|---|
| Annotated Paper List | Bibliographic information and summaries of 25–30 selected papers. |
| Comparative Analysis | Comparison of datasets, methods, evaluation metrics, and reported findings. |
| Taxonomy | Classification of eight representative papers into major research categories. |
| Datasets and Evaluation | Overview of public datasets and evaluation metrics used in the literature. |
| Research Gaps | Identification of limitations, unresolved challenges, and future research opportunities. |

## Paper Reproduction Experiments

Two selected research papers are investigated through practical reproduction experiments.

### Reproduction 1: [Paper Title]

- **Research Focus:** [Add research focus]
- **Dataset:** [Add dataset]
- **Methodology:** [Add implemented methodology]
- **Objective:** Reproduce the selected paper's experimental approach and examine its reported findings.

### Reproduction 2: CY-Bench

**Paper:** *CY-Bench: A Comprehensive Benchmark Dataset for Sub-National Crop Yield Forecasting*

- **Research Focus:** Sub-national crop yield forecasting.
- **Dataset:** CY-Bench.
- **Experimental Crop:** Maize.
- **Study Region:** Netherlands (NL).
- **Approach:** Feature-engineered machine learning paradigm.
- **Models:** Ridge Regression, Random Forest, LightGBM, and XGBoost.

The experiment investigates the feature-engineered machine learning approach using a sample-based reproduction setup.

The implementation includes data preparation, feature processing, model training, evaluation, and comparison of experimental results.

**Note:** The reproduction is a limited experimental study and should not be interpreted as a complete replication of all original CY-Bench experiments.

Detailed configurations, commands, results, and logs are available in the corresponding reproduction directory.

## Datasets and Evaluation Metrics

The project examines agricultural data sources used in crop yield forecasting, including:

- Weather and climate observations.
- Soil characteristics and moisture information.
- Satellite imagery and vegetation indices.
- Crop calendars and geographical information.
- Historical crop yield observations.

Common evaluation metrics investigated include:

- Coefficient of Determination (R²).
- Root Mean Squared Error (RMSE).
- Mean Absolute Error (MAE).
- Mean Absolute Percentage Error (MAPE), where applicable.

Dataset characteristics, metric definitions, and their usage across selected studies are documented in `literature_review/datasets_and_metrics.md`.

## Research Gaps and Future Directions

The literature review investigates challenges such as:

- Limited geographic generalization across different agricultural regions.
- Challenges in integrating heterogeneous agricultural data.
- Model robustness under changing climate conditions.
- Data availability and consistency.
- Interpretability and reproducibility of complex predictive models.

The final research-gap analysis is based on evidence from the reviewed papers and comparative observations made by the team.

See `literature_review/research_gaps.md` for the detailed discussion.

## Team Contributions

This is a collaborative academic project.

Team members contribute to:

- Research paper selection and annotation.
- Literature review and comparative analysis.
- Taxonomy development.
- Dataset and evaluation analysis.
- Research-gap identification.
- Reproduction implementation and experimentation.
- Documentation and presentation preparation.

Individual paper contributions and annotated PDFs are maintained in the literature review directory.

## Reproducibility

To support reproducibility, the repository maintains:

- Source code and experimental scripts.
- Dataset descriptions and preprocessing configurations.
- Model configurations and experiment settings.
- Execution commands.
- Experimental results and comparison tables.
- Training and execution logs.

Refer to the individual reproduction README files for detailed instructions.

## Technologies and Tools

The project uses relevant tools and technologies for data processing and machine learning, including:

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn (where applicable)
- XGBoost
- LightGBM
- Jupyter Notebook
- Git and GitHub

## Project Duration

**Duration:** 2 Weeks

The project covers literature collection, paper annotation, comparative analysis, taxonomy development, dataset investigation, reproduction experiments, documentation, and final presentation.

## Acknowledgements

We acknowledge the authors of the selected research papers and the developers of publicly available agricultural datasets, benchmarks, and open-source implementations that support this study.

---

*Academic project on Crop Yield Prediction and Precision Agriculture — Literature Survey and Research Reproduction Study.*
