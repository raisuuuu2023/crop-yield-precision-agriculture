# Taxonomy of Machine Learning for Crop Yield Prediction and Precision Agriculture

> **Working taxonomy:** The categories below organize the papers whose
> identities or contributions could be recovered from the project notes.
> The full P01--P30 bibliography was not available during preparation.
> Do not treat this as a complete placement of every surveyed paper
> until the paper inventory is checked.

## 1. Taxonomy tree

``` text
Crop Yield Prediction and Precision Agriculture
|
+-- A. Conventional machine learning on structured data
|   +-- A1. Weather / historical-yield feature engineering
|   |   +-- P17: Aman rice yield prediction in Bangladesh
|   +-- A2. Benchmark baselines and tabular environmental features
|       +-- P08: CY-Bench baseline and benchmark workflows
|
+-- B. Remote-sensing and vegetation-index approaches
|   +-- B1. Satellite-derived crop-condition features
|   |   +-- P06: VITA (provisional placement; verify exact input and architecture)
|   +-- B2. Geospatial imagery and intra-field regression
|       +-- FARM: Fine-Tuning Geospatial Foundation Models for
|           Intra-Field Crop Yield Regression
|
+-- C. Multimodal data fusion
|   +-- C1. Weather + satellite / vegetation information
|       +-- CropNet (2024)
|   +-- C2. Weather + soil + remote-sensing benchmark data
|       +-- P08: CY-Bench (also belongs to A2)
|
+-- D. Deep learning and spatiotemporal representation learning
|   +-- D1. CNN / recurrent / graph / transformer approaches
|   |   +-- CropNet (2024)
|   +-- D2. Variational representation learning
|       +-- P06: VITA (provisional; verify)
|
+-- E. Geospatial foundation models and advanced contextual methods
|   +-- E1. Foundation-model fine-tuning
|   |   +-- FARM
|   +-- E2. Retrieval-augmented multi-scale prediction
|       +-- Retrieval-Augmented Multi-scale Framework for
|           County-Level Crop Yield Prediction Across Large Regions
|
+-- F. Benchmarking and evaluation frameworks
    +-- F1. Multi-country sub-national benchmark
        +-- P08: CY-Bench
```

**Note:** Papers can appear in more than one branch because the taxonomy
uses multiple dimensions: learning method, input data and research
contribution. P08, for example, is both a benchmark and a source of
structured multimodal predictors.

## 2. Category descriptions

### A. Conventional machine learning on structured data

These methods use tabular predictors such as historical yield, rainfall,
temperature and other environmental variables. Common model families
include linear regression, Random Forest, support-vector regression and
gradient boosting (e.g., XGBoost and LightGBM).

**Representative paper:** P17, *A Comparative Study of Machine Learning
Models for Predicting Aman Rice Yields in Bangladesh*.

**Strengths:** Relatively low computational cost, easier implementation
and useful baselines.

**Challenges:** Dependence on feature engineering, limited ability to
learn complex spatial patterns, and potential difficulty transferring
across regions or unseen years.

### B. Remote-sensing and vegetation-index approaches

These approaches use satellite observations to estimate crop condition,
canopy development and vegetation dynamics. Inputs may include
multispectral bands and indices such as NDVI, EVI, fPAR and
water-related indices.

**Representative papers:** P06 (provisional placement) and FARM.

**Strengths:** Broad-area monitoring and spatially detailed crop
information.

**Challenges:** Cloud cover, mixed pixels, temporal gaps, crop-mask
errors and differences between satellite resolution and yield-label
resolution.

### C. Multimodal data fusion

These methods combine complementary data sources, for example weather,
soil, satellite imagery and historical yield. Fusion may occur at
feature level, representation level or prediction level.

**Representative papers:** CropNet and CY-Bench.

**Strengths:** Different modalities capture different drivers of crop
growth.

**Challenges:** Missing modalities, incompatible spatial/temporal
resolutions, high data-processing cost and difficulty identifying each
modality's contribution without ablation studies.

### D. Deep learning and spatiotemporal representation learning

Deep neural networks learn features from imagery, sequences and
structured spatial relationships. Relevant families include CNNs, LSTMs,
graph neural networks and vision transformers.

**Representative paper:** CropNet.

**Strengths:** Can learn complex nonlinear and spatiotemporal
representations from large datasets.

**Challenges:** Data and compute requirements, interpretability,
overfitting when labelled data are limited, and the need for rigorous
temporal/spatial validation.

### E. Geospatial foundation models and advanced contextual methods

This emerging category uses pretrained geospatial representations or
retrieved contextual information to support yield prediction at
different spatial scales.

**Representative papers:** FARM and *Retrieval-Augmented Multi-scale
Framework for County-Level Crop Yield Prediction Across Large Regions*.

**Strengths:** Potential reuse of broad geospatial knowledge, richer
contextual representations and improved handling of spatial scale.

**Challenges:** Domain mismatch, expensive fine-tuning, dependence on
pretrained data, reproducibility and the need for comparisons with
simpler baselines.

### F. Benchmarking and evaluation frameworks

Benchmark studies provide standardized datasets, baselines and
evaluation protocols. They support more reliable comparisons across
models, years and regions.

**Representative paper:** CY-Bench.

**Strengths:** Common data and evaluation settings improve
reproducibility and expose generalization challenges.

**Challenges:** Benchmark coverage may still be uneven across crops,
countries, spatial scales and management systems.

## 3. Methodological evolution

  -----------------------------------------------------------------------
  Stage                   Dominant approach       Main development
  ----------------------- ----------------------- -----------------------
  Earlier approaches      Statistical models and  Prediction from
                          conventional ML         historical yield and
                                                  weather variables

  Feature-engineering     Random Forest and       Nonlinear relationships
  stage                   boosting                and manually designed
                                                  environmental features

  Remote-sensing stage    Satellite indices and   Crop-condition
                          imagery                 information at larger
                                                  spatial coverage

  Multimodal stage        Weather + satellite +   Integration of
                          soil                    complementary
                                                  environmental
                                                  information

  Deep-learning stage     CNN, LSTM, GNN and      Learned spatial and
                          transformers            temporal
                                                  representations

  Emerging stage          Geospatial foundation   Pretrained geospatial
                          models and              knowledge and
                          retrieval-augmented     multi-scale contextual
                          learning                prediction
  -----------------------------------------------------------------------

This is a broad conceptual progression, not a claim that every method
appeared in a strict chronological sequence. Verify publication years
and individual paper placements against the complete bibliography.

## 4. Paper placement register

  -------------------------------------------------------------------------------
  Paper / study         Primary category      Secondary         Confidence
                                              category          
  --------------------- --------------------- ----------------- -----------------
  P06 -- VITA           Variational /         Remote sensing    Medium; verify
                        representation        (provisional)     full methods
                        learning                                

  P08 -- CY-Bench       Benchmarking          Structured ML,    High
                                              multimodal        
                                              environmental     
                                              data              

  P17 -- Aman rice      Conventional ML       Weather/yield     High
                                              structured data   

  CropNet (2024)        Multimodal deep       Spatiotemporal    High
                        learning              learning          

  FARM                  Geospatial foundation Remote sensing /  High
                        models                intra-field       
                                              regression        

  Retrieval-Augmented   Retrieval-augmented   County-level      High
  Multi-scale Framework multi-scale learning  geospatial        
                                              prediction        
  -------------------------------------------------------------------------------

## 5. Papers awaiting verified placement

The project directory previously showed literature-review notes for P12,
P14 and P18, but their titles and methods were not recoverable from the
available notes. P01--P05, P07, P09--P11, P13, P15--P16, P19 and
P20--P30 also need to be checked against the final paper list.

Add each paper to the register using: - Paper ID and exact title -
Publication year - Crop and geographic region - Input data modalities -
Main model family - Prediction scale (field, pixel, district, county or
region) - Primary and secondary taxonomy branches

Do not assign papers based on title alone; inspect the methods and data
sections.

## 6. Main synthesis

The literature moves from models using structured weather and yield
records toward satellite-informed multimodal learning, spatiotemporal
deep learning and geospatial foundation-model approaches. However,
greater model complexity does not automatically ensure better
future-year or cross-region performance. Reliable evaluation, data
quality, transferability and uncertainty remain central issues.
