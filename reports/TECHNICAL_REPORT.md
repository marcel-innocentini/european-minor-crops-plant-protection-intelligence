# Technical Report - European Minor Crops & Plant Protection Data Intelligence

## Executive summary

This independent project implements a reproducible data pipeline connecting public EUMUDA minor-use evidence with official Eurostat crop-production and pesticide statistics. It demonstrates data analysis, QA/QC, scientific programming, R/Python reproducibility and decision-support outputs relevant to EPPO/MUCF analytical work.

### Current evidence base
- 6,919 individual EUMUDA needs; 3,873 grouped rows.
- 319 crop EPPO codes; 1,272 pest/target EPPO codes; 26 countries.
- 4,838 EUMUDA Minor/Major crop-status records; 1,110 crop EPPO codes.
- 924,012 reported observations across four Eurostat datasets.
- 3,642 unique crop-pest edges.
- 216 Eurostat crop categories classified for taxonomic harmonisation.
- 39 Eurostat-to-EPPO mappings now validated for the strict analytical path: 21 deterministic exact matches plus 18 T2 matches confirmed against public EPPO Global Database common-name evidence.
- Two T2 candidates remain outside strict analyses pending stronger species-level evidence: Kiwis->ATIDE and Blueberries->VACCO. Brassicas (V1000) and Oranges (T1000) were reclassified as aggregate Eurostat groupings because the same codelist contains explicit component categories; they are not valid one-to-one EPPO mappings.

## Pipeline

1. Acquisition - official HTTP/SDMX endpoints; raw immutable snapshots; SHA-256 manifests.
2. Normalization - wide Eurostat TSV to long fact tables; flags and original source cells retained.
3. EUMUDA QA - unique need IDs; semantic duplicate audit; priority reconciliation; crop-status conflict detection.
4. Taxonomy - EPPO codes preferred; aggregate Eurostat categories blocked from forced one-to-one mapping; public EPPO pages used to validate T2 candidates.
5. Integration - crop-country-year area facts; pesticide-use top classes kept separate from hierarchical subclasses; EUMUDA crop status linked with explicit cardinality checks.
6. Analysis - official priority profiles, crop-pest network, country similarity, balanced-panel crop trends and experimental MURPI.
7. Cross-validation - independent Python and R implementations; automated pipeline tests and deterministic-output tests.
8. Delivery - Tableau-ready CSVs, static dashboard, 300-dpi figures, Excel workbook, manuscript, technical report and local release candidate.

## Key QA findings

### Eurostat
AEI_PESTUSE has 123,567 reported observations in a 1,265,220-cell downloaded dimensional universe (9.77%). Missing values are not zeros. Pesticide-use reporting is therefore treated as sparse, non-random evidence rather than a complete exposure matrix.

### EUMUDA grouped vs detailed priority
The detailed score reconstruction gives 10,463 points, while published grouped prioritytotal sums to 10,062. All 3,642 crop-pest pairs occur in both views, but 515 pairs differ. The grouped published score is used as authoritative for grouped ranking.

### Minor/Major status qualifiers
At EPPO crop-by-country level, 4,457 keys are internally consistent and 38 contain both minor and major status because qualifiers change classification. These are retained as mixed_by_qualifier rather than resolved by majority vote.

### Crop crosswalk
Of 216 Eurostat crop categories:
- 108 are aggregate/composite and deliberately receive no single EPPO code;
- 21 T1 mappings are validated exact deterministic matches;
- 18 T2 mappings are validated against public EPPO common-name evidence;
- 2 broad one-to-many labels (Kiwis and Blueberries) are explicitly excluded from one-to-one mapping;
- 9 are ambiguous individual categories;
- 58 individual categories require controlled review.

The previous operational pipeline accepted T1 plus all T2 candidates (43 mappings). The strict-v2 path accepts only the 39 validated mappings.

### Strict-v2 integration impact
The strict-v2 crop-country-year fact contains 9,132 rows. The former 43-mapping sensitivity set contained 10,152 rows. Excluding two broad one-to-many labels plus two Eurostat aggregate groupings removes 1,020 integrated rows, but only 12 rows with any reported top-level pesticide-use quantity in kilograms. This is a favourable trade-off between coverage and evidential rigor.

## Main analytical results

### Highest crop priority totals in public EUMUDA
Carrot 373; strawberry 352; terrestrial ornamentals 348; onion 339; hop 321; raspberry 302; apple 294; white cabbage 267; cucumber 265; tomato 232.

### Highest pest weighted priority degrees
Drosophila suzukii 334; Tetranychus urticae 248; Botrytis cinerea 192; Delia radicum 185; Thrips tabaci 163.

### MURPI strict-v2 - experimental
The main MURPI path now uses only validated Eurostat-to-EPPO mappings. Thirty-two validated mapped crops have the required area/profile intersection and 31 have complete MURPI component data.

Five components:
1. percentile of published grouped EUMUDA priority points;
2. percentile of member-country spread;
3. percentile of unique EUMUDA pest codes;
4. reported minor-crop share;
5. percentile of log-transformed median annual Eurostat area, 2019-2024.

Pesticide-use evidence is deliberately excluded from the score because reporting is sparse and non-random; coverage remains visible as a separate field.

Equal-weight strict-v2 leading crops:
1. carrot - 87.75;
2. raspberry - 85.00;
3. apple - 80.81;
4. pear - 79.57;
5. spinach - 78.75;
6. tobacco - 77.50;
7. garlic - 75.94;
8. leek - 75.70;
9. sweet cherry - 72.69;
10. hop - 72.58.

Python and R reproduce strict-v2 scores and ranks exactly across 31 complete cases. Compared with the older 43-mapping model, the 31 common complete cases have median absolute rank movement of 1 position and a maximum of 4.

### Country clusters
Best Jaccard/hierarchical solution: k=5, mean silhouette approximately 0.045. Interpretation: weak clustering. The analysis does not claim strong natural regional groupings.

### Balanced-panel area trends using validated mappings
Selected results:
- Garlic +8.95%/year, R2 0.603.
- Hemp +8.95%/year, R2 0.829.
- Avocados +7.61%/year, R2 0.868.
- Hops +1.06%/year, R2 0.584.
- Tobacco -2.47%/year, R2 0.126; the weak fit prevents strong interpretation of the decline.

## Pesticide-use policy

Pesticide-use values are not converted from missing to zero. Only top-level pesticide classes are combined to avoid double counting subclasses. Because reporting is sparse and non-random, pesticide use is treated as coverage/context and is excluded from MURPI scoring.

## Reproducibility

- Python ETL and analytics run with the QGIS Python environment.
- R 4.3.3 independently reproduces strict-v2 MURPI scores and ranks exactly.
- End-to-end orchestrator: 21/21 steps passed in the last full run.
- Automated integrity/unit test suite: 9/9 passed in the established pipeline.
- Additional strict-v2 smoke and cross-validation checks passed.
- Normalized Eurostat gzip outputs were tested for deterministic SHA-256 identity across repeated runs.
- Static dashboard executes in Microsoft Edge headless.
- Tableau-ready extracts are stored under the tableau folder.
- Native Tableau workbook remains unvalidated because Tableau is not installed on the connected device.

## Release governance

- Local release candidate v0.1.0 exists but predates strict-v2 EPPO validation and should be treated as superseded for the next public release.
- The next release candidate should package the strict-v2 crosswalk, strict-v2 integrated fact, updated MURPI, figures and report.
- Public GitHub repository creation remains pending because the available GitHub connector cannot create a new repository.
- Zenodo deposition must occur only after a stable public release; no DOI will be fabricated or pre-filled.

## Remaining scientific work

1. Review high-value ambiguous/unmatched mappings and refine broad one-to-many crop concepts only where needed.
2. Curate high-value T4 unmatched crops using controlled EPPO evidence.
3. Benchmark MURPI against independent expert or historical prioritisation decisions.
4. Validate crop-area metric choice by crop family where relevant.
5. Complete broader novelty/literature review before manuscript submission.
6. Produce journal-specific manuscript DOCX/PDF only after the method is frozen.
