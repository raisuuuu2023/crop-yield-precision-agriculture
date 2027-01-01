# Datasets and Evaluation in Crop Yield Prediction

> **Scope note:** This is a working survey file based on the papers and
> notes currently recovered from the project. Verify dataset versions,
> exact spatial/temporal coverage, units, and metric values against each
> original paper before submission. A dataset used in a reproduction is
> not automatically the dataset used in the original paper.

## 1. Main datasets and data sources

  --------------------------------------------------------------------------------------
  Dataset / source       Main variables or    Coverage /         How it is used
                         modality             resolution noted   
                                              in the reviewed    
                                              material           
  ---------------------- -------------------- ------------------ -----------------------
  **CY-Bench**           Yield labels,        Sub-national maize Standardized benchmark
                         weather, soil        and wheat; 38      for sub-national yield
                         moisture, soil       maize-producing    forecasting and
                         properties,          and 29             cross-region/temporal
                         vegetation indices   wheat-producing    evaluation
                                              countries          

  **CropNet**            County-level yield,  United States;     Multimodal
                         weather, Sentinel-2  corn, cotton,      deep-learning
                         imagery and          soybeans and       experiments and
                         satellite-derived    winter wheat       comparisons of
                         vegetation                              spatial/temporal
                         information                             prediction

  **Bangladesh Bureau of District-level rice  Bangladesh; a      Yield reference/target
  Statistics (BBS)**     yield statistics     Boro-rice study    data for district-level
                                              reviewed data from rice mapping and
                                              2006--2021         modelling

  **CIMMYT--BARC--BRRI   Field-measured rice  Bangladesh;        Independent field-level
  crop-cut data**        yield                reviewed Boro-rice validation of rice
                                              study reports      yield maps; not used to
                                              2,946 observations train the district-wide
                                              in 2019--2020 and  RF model in that study
                                              1,845 in           
                                              2020--2021 across  
                                              five districts     

  **Dryad Bangladesh     Weather factors and  District-level,    Public substitute
  rice-weather dataset** yield for Aus, Aman  45-year series, as dataset for the P17
                         and Boro rice        recorded in the    reproduction; it is not
                                              project            the original P17
                                              reproduction notes dataset

  **MODIS MOD09GA.061**  Daily surface        500 m; Boro        Derivation of
                         reflectance bands    growing-season     vegetation, water and
                         1--7                 observations in    crop-condition indices
                                              the reviewed       
                                              Bangladesh study   

  **Sentinel-2**         Multispectral        Spatial/temporal   Field/county-scale crop
                         optical satellite    coverage depends   monitoring and
                         imagery              on the study       image-based yield
                                                                 prediction

  **AgERA5**             Temperature,         Daily,             Weather and climate
                         precipitation,       approximately 0.1° predictors
                         radiation, reference in CY-Bench notes  
                         evapotranspiration                      
                         and vapour-pressure                     
                         deficit                                 

  **GLDAS**              Soil moisture        Daily,             Soil-water availability
                         (including           approximately      predictors
                         surface/root-zone    0.25° in CY-Bench  
                         measures)            notes              

  **WISE soil data**     Available water      Static soil        Soil characteristics in
                         capacity, bulk       properties;        CY-Bench
                         density and drainage approximately      
                                              0.0083° in         
                                              CY-Bench notes     

  **JRC fPAR / MODIS     Fraction of absorbed JRC fPAR           Satellite-derived crop
  NDVI**                 photosynthetically   approximately 500  growth and
                         active radiation /   m and dekadal;     canopy-condition
                         vegetation index     MODIS NDVI         predictors
                                              approximately      
                                              0.05° and 8-day in 
                                              CY-Bench notes     
  --------------------------------------------------------------------------------------

### Important dataset distinctions

-   **Yield target data** are not the same as predictor data. Yield
    statistics or crop-cut measurements provide the label; weather, soil
    and satellite products provide explanatory features.
-   **Spatial scale matters:** field, pixel, district, county and
    administrative-region predictions are different tasks. Results
    should not be compared as if they were measured at the same scale.
-   **The P17 reproduction uses a substitute dataset.** Clearly label it
    as a substitute and do not claim an exact reproduction of the
    original dataset or its RMSE.
-   **CY-Bench is both a dataset and a benchmark framework.** Its value
    includes standardized evaluation, not only the number of predictor
    variables.

## 2. Common evaluation metrics

  -----------------------------------------------------------------------
  Metric                  What it measures        Interpretation
  ----------------------- ----------------------- -----------------------
  **RMSE**                Square root of mean     Lower is better;
                          squared prediction      penalizes large errors
                          error                   more strongly

  **MAE**                 Mean absolute           Lower is better; easier
                          prediction error        to interpret in the
                                                  target's units

  **MSE**                 Mean squared prediction Lower is better;
                          error                   expressed in squared
                                                  target units

  **R²**                  Proportion of target    Higher is generally
                          variance explained      better; can be negative
                          relative to a mean      on test data
                          baseline                

  **MAPE**                Mean absolute           Lower is better; can be
                          percentage error        unstable when actual
                                                  yields are zero or
                                                  close to zero

  **NRMSE**               RMSE normalized by a    Lower is better; the
                          stated scale, such as   normalization
                          mean or range           definition must be
                                                  reported

  **Pearson correlation   Strength of linear      Closer to +1 indicates
  (r)**                   association between     stronger positive
                          predictions and         association;
                          observations            correlation alone does
                                                  not measure error
  -----------------------------------------------------------------------

**Comparison caution:** RMSE and MAE depend on the target units and
scale. Compare them only when target units, normalization, spatial
aggregation and test sets are compatible. R² can also change
substantially with the variance of the test set.

## 3. Validation strategies

1.  **Random train/test split:** Useful for an initial experiment, but
    may mix years or nearby locations across training and testing and
    overstate future performance.
2.  **Temporal holdout:** Train on earlier years and test on later,
    unseen years. Better reflects operational forecasting.
3.  **Leave-One-Year-Out (LOYO):** Hold out one year at a time to test
    sensitivity to unseen seasons.
4.  **Walk-forward validation:** Train on historical years, predict the
    next year, then expand the training window. This mirrors repeated
    real-world forecasting.
5.  **Spatial holdout / cross-region evaluation:** Hold out locations or
    administrative regions to test geographical transfer.
6.  **Independent field validation:** Compare satellite/model estimates
    with crop-cut or field measurements collected independently of model
    training.

## 4. How the reviewed papers use evaluation

-   **CY-Bench (P08):** Provides a benchmark setting for sub-national
    maize and wheat forecasting. The reviewed materials describe LOYO
    and temporal evaluation, with error and correlation-based
    diagnostics. Report the exact split and metric definitions from the
    paper for each result.
-   **P17 Aman rice:** The paper's reported Random Forest result in the
    project notes is R² = 0.964 and RMSE = 5.44. Verify the table, units
    and split in the original paper before final submission. The team's
    public Dryad substitute experiment must be reported separately.
-   **CropNet:** The reviewed notes identify 2022 prediction and
    one-year-ahead experiments. Extract the exact split definitions and
    full metric values from the article before comparing architectures.
-   **Bangladesh Boro rice mapping study:** Uses BBS district yield
    records as reference data and independent CIMMYT--BARC--BRRI
    crop-cut measurements for validation of yield maps.
-   **Other reviewed papers (VITA, FARM and retrieval-augmented
    multi-scale framework):** Add their exact datasets, split strategies
    and metrics only after checking their methods and results sections.
    Do not fill missing values by inference.

## 5. Recommended reporting standard for this survey

For every paper, record: (a) crop and geography, (b) yield target and
unit, (c) spatial resolution, (d) years covered, (e) predictor
modalities, (f) train/validation/test split, (g) metric definitions, and
(h) whether the reported result is from the original paper or your
reproduction. This prevents misleading comparisons across different
datasets and evaluation designs.
