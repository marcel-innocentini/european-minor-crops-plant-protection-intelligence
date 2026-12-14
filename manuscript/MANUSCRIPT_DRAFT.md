# European Minor Crops & Plant Protection Data Intelligence: a reproducible framework for cross-source prioritisation

## Abstract - draft

Minor-use plant protection in Europe is characterised by heterogeneous national definitions, fragmented crop and pest nomenclatures, incomplete pesticide-use reporting and country-specific priority setting. We developed a reproducible data-integration framework combining Eurostat crop production and pesticide statistics with public EUMUDA minor-use needs, grouped priority information and national minor/major crop-status data. Immutable raw snapshots, SHA-256 provenance, source flags and explicit missingness were retained throughout. Four Eurostat datasets were normalised: APRO_CPSH1 (389,932 observed cells), APRO_CPNH1 (372,817), AEI_FM_SALPEST09 (37,696) and AEI_PESTUSE (123,567). The public EUMUDA interfaces yielded 6,919 individual needs covering 26 countries, 319 crop EPPO codes and 1,272 pest/target codes; 3,873 grouped rows representing 3,642 unique crop-pest pairs; and 4,838 national crop-status records covering 1,110 crop EPPO codes in 23 countries.

A conservative Eurostat-to-EPPO crop crosswalk was built without automatic fuzzy acceptance. Of 216 Eurostat crop categories, 108 were classified as aggregate/composite and explicitly excluded from one-to-one taxonomic assignment after explicit grouping review. Twenty-one mappings were validated through unique deterministic exact-name evidence. A further 22 unique singular/plural candidates were checked against public EPPO Global Database pages; 18 were promoted after direct English common-name support, two remained outside the strict analytical set pending stronger species-level evidence, and two (Brassicas and Oranges) were reclassified as Eurostat statistical groupings with explicit subcategories. The resulting strict-v2 path contains 39 validated mappings.

An experimental Minor Use Risk & Priority Index (MURPI) was calculated only after taxonomic validation and uses five transparent components: published grouped EUMUDA priority, member-country spread, pest diversity, reported minor-crop share and Eurostat crop-area scale. Pesticide-use quantities are retained as coverage/context but excluded from the score because the use dataset is structurally sparse and non-random. Thirty-one crops met complete-case criteria in the strict-v2 analytical intersection. Python and R implementations reproduced equal-weight scores and ranks exactly. Relative to the former 43-mapping sensitivity set, the 31 common complete cases showed a median absolute rank movement of one position and a maximum of four.

A source-consistency audit found that recalculating individual EUMUDA priority scores (priority 1 = 4 points; x = 1; 0 = 0) produced 10,463 points, whereas the public grouped table reports 10,062. All 3,642 unique crop-pest pairs were present in both views, but 515 pairs differed numerically, indicating aggregation rules beyond a simple sum of individual records. The grouped published priority total is therefore treated as authoritative for grouped analyses, while the detailed table is retained for audit and country profiles.

The framework demonstrates that scientifically defensible minor-use intelligence requires explicit separation of reported absence from missingness, national crop status from Europe-wide classifications, pesticide sales from crop-specific use, and authoritative grouped indicators from reconstructed metrics. The project provides auditable inputs for prioritisation, network analysis and decision-support dashboards while documenting unresolved interoperability and coverage limitations.

## 1. Introduction

Minor uses are inherently Member-State-specific under the European plant-protection framework. The practical challenge is not simply to identify crops with small acreage, but to connect crop significance, reported protection needs, plant-health targets, available solutions and national definitions in a transparent and reproducible system.

EUMUDA provides operational infrastructure for minor-use needs and crop status, while Eurostat provides harmonised agricultural and pesticide statistics. These systems use different vocabularies and levels of aggregation. Eurostat crop classes frequently represent statistical aggregates; EUMUDA uses EPPO crop and pest identifiers and country-level needs. A direct unqualified join would therefore create false matches and false precision.

This study develops an integration layer that preserves source semantics, quantifies uncertainty and distinguishes strict evidence-supported mappings from exploratory mappings.

## 2. Data sources

### 2.1 Eurostat
- APRO_CPSH1 - crop production in EU standard humidity, 2000-2026 snapshot.
- APRO_CPNH1 - crop production in national humidity, 2000-2026 snapshot.
- AEI_FM_SALPEST09 - pesticide sales, 2011-2024.
- AEI_PESTUSE - pesticide use in agriculture, 2010-2024.

Observed-cell completeness in the downloaded multidimensional universes was 69.66%, 67.59%, 62.82% and 9.77%, respectively. Missing/suppressed cells were retained explicitly and never converted to zero.

### 2.2 EUMUDA
The current public interfaces returned:
- 6,919 individual needs;
- 3,873 grouped rows;
- 4,838 minor/major crop-status rows.

The individual needs span 2017-2024. The crop-status dataset is substantially more recent: 4,835 of 4,838 records report last_update_year = 2025.

### 2.3 EPPO identifiers
EPPO codes are used as preferred crop and pest identifiers where available. Public EPPO Global Database pages were used to validate candidate crop mappings. No restricted EPPO Data Portal endpoint was bypassed; registered bulk services remain a potential future enhancement.

## 3. Methods

### 3.1 Reproducible acquisition
Each raw HTTP response is preserved. Acquisition logs record source URL, UTC retrieval time, file size and SHA-256 digest. Raw data are immutable.

### 3.2 Eurostat normalisation
Wide TSV files were converted to long format while retaining source dimensions, time period, numeric value, source status flag, original source cell and explicit missing/suppressed indicators.

### 3.3 EUMUDA audit
Individual and grouped EUMUDA views were acquired from public endpoints used by the official DataTables interfaces. Priority semantics were taken from the public explanatory interface:
- priority 1: top-50 national priority, 4 points;
- priority x: lower priority, 1 point;
- priority 0: need to be removed, 0 points.

### 3.4 Taxonomic harmonisation
No fuzzy match is publication-eligible by default. Eurostat crop labels are first classified into aggregate/composite versus potentially individual categories.

The first deterministic pass produced:
- 21 T1 exact unique mappings;
- 22 T2 unique singular/plural candidates;
- 9 ambiguous individual mappings;
- 58 unmatched potentially individual categories;
- 108 aggregate/composite categories that must not receive one EPPO code after explicit grouping review.

All 22 T2 candidates were subsequently checked against public EPPO Global Database taxon pages. Eighteen candidates had direct English common-name support and were promoted into the strict-v2 validated set. Further review showed that Brassicas (V1000) and Oranges (T1000) are Eurostat statistical groupings with explicit subcategories in the same codelist, so they were reclassified as aggregates rather than retained as taxonomic candidates. Two broad Eurostat crop labels were instead classified as one-to-many taxonomic concepts using EUMUDA evidence: Kiwis spans multiple Actinidia concepts (including ATIDE, ATICH and ATIAR), while Blueberries spans multiple Vaccinium concepts (including VACCO and VACAN). Neither receives a single EPPO code.

The strict-v2 crosswalk therefore contains 39 validated mappings.

### 3.5 Integrated crop-country-year fact
For validated mappings, Eurostat crop area and top-level pesticide-use classes are linked by crop, country and year. Pesticide hierarchy is restricted to top-level classes to avoid double counting subclasses. EUMUDA minor/major crop status is added after qualifier-aware collapse. Join cardinality is checked explicitly.

The strict-v2 integrated fact contains 9,132 crop-country-year rows. The earlier 43-mapping sensitivity fact contained 10,152 rows. Excluding two broad one-to-many labels and two Eurostat aggregate groupings removes 1,020 rows but only 12 rows with any reported top-level pesticide-use kg quantity.

### 3.6 MURPI strict-v2
MURPI is an experimental analytical construct, not an official MUCF or EPPO indicator. The strict-v2 implementation uses five components:
1. percentile of published grouped EUMUDA priority points;
2. percentile of member-country spread;
3. percentile of unique EUMUDA pest codes;
4. reported minor-crop share among available national crop-status records;
5. percentile of log-transformed median annual reported Eurostat area, 2019-2024.

The equal-weight scenario assigns 0.20 to each component. Additional need-heavy and scale-balanced scenarios are retained as sensitivity analyses. Pesticide-use values are not scored because their reporting coverage is sparse and non-random.

## 4. Results

### 4.1 EUMUDA structure
The 6,919 individual needs cover 26 countries, 319 crops, 1,272 pest/target codes and 12 plant-protection functions. The largest numbers of individual records were reported for Estonia (1,251) and Slovenia (1,071). These counts should not be interpreted as underlying biological incidence because reporting waves and national data coverage differ.

### 4.2 Network structure
The grouped dataset contains 3,642 unique crop-pest pairs. Highly connected or high-priority targets include Drosophila suzukii, Tetranychus urticae, Botrytis cinerea, Delia radicum and Thrips tabaci. Network centrality reflects reported EUMUDA needs rather than epidemiological prevalence.

### 4.3 Crosswalk validation
The strict-v2 set contains 39 mappings supported by either deterministic exact EUMUDA-based matching or public EPPO Global Database common-name evidence. This replaces the earlier operational practice of accepting all 22 singular/plural candidates.

### 4.4 MURPI strict-v2
Thirty-two validated mapped crops entered the area/profile analytical intersection and 31 had complete data for all five MURPI components.

Under the equal-weight baseline, the leading crops were:
1. carrot (87.75);
2. raspberry (85.00);
3. apple (80.81);
4. pear (79.57);
5. spinach (78.75);
6. tobacco (77.50);
7. garlic (75.94);
8. leek (75.70);
9. sweet cherry (72.69);
10. hop (72.58).

Independent R recomputation reproduced Python scores and ranks exactly across all 31 complete cases.

Compared with the former 43-mapping sensitivity model:
- 31 complete cases occur in both versions;
- four old complete cases are excluded from strict-v2: two unresolved broad-label mappings (VACCO, ATIDE) and two Eurostat aggregate groupings (1BRSG, CIDSI);
- median absolute rank movement among common cases is 1;
- maximum absolute rank movement is 4.

This indicates that stricter taxonomic governance reduces coverage while leaving the common-case ranking broadly stable.

### 4.5 EUMUDA grouped-vs-detailed reconciliation
Individual-score reconstruction totals 10,463 points; the grouped table totals 10,062. The pair universe is identical (3,642), but 515 pairs differ. Seventy-nine country-crop-pest combinations contain multiple detailed records, often involving different area/function/priority contexts. Consequently, the public grouped prioritytotal is used directly for grouped analyses rather than replaced by a reconstructed total.

### 4.6 Balanced-panel area trends
Balanced-country panels were used to reduce reporting-entry bias. Examples restricted to validated crop mappings include:
- garlic: +8.95%/year, R2 = 0.603;
- hemp: +8.95%/year, R2 = 0.829;
- avocado: +7.61%/year, R2 = 0.868;
- hop: +1.06%/year, R2 = 0.584;
- tobacco: -2.47%/year, R2 = 0.126.

The tobacco slope has weak fit and is not interpreted as a robust decline.

### 4.7 Country similarity
The best exploratory Jaccard/hierarchical solution had k = 5 and mean silhouette approximately 0.045. This weak separation is treated as a negative result: the analysis does not infer strong natural regional clusters from the current EUMUDA need profiles.

## 5. Discussion

The principal methodological lesson is that data integration is constrained more by semantic compatibility than by file acquisition. A statistically broad Eurostat category may not have a meaningful single EPPO crop code. Likewise, national pesticide sales cannot be allocated to specific crops without additional evidence, and missing pesticide-use observations cannot be interpreted as zero use.

The strict-v2 crosswalk deliberately sacrifices coverage for validity. Public EPPO evidence was sufficient to promote 18 of 22 initially provisional singular/plural mappings. Two cases remain unresolved at species breadth, while two others were reclassified as Eurostat aggregates. This demonstrates why seemingly intuitive name matches should not automatically enter a publication-grade integrated dataset.

MURPI should be interpreted as a methodological demonstrator. Its value lies in transparent component construction, missingness handling, sensitivity analysis, explicit taxonomic eligibility and cross-language reproducibility rather than in claiming a definitive Europe-wide policy ranking.

## 6. Limitations
- Public EUMUDA needs are heterogeneous in reporting year and national submission coverage.
- Grouped EUMUDA priority totals do not equal a simple reconstruction from the current detailed view.
- Kiwis and Blueberries are explicit broad one-to-many labels and receive no single EPPO code; Brassicas and Oranges are Eurostat aggregates.
- Nine ambiguous and 58 unmatched potentially individual Eurostat crop categories remain unresolved.
- Pesticide-use data have substantial structural sparsity.
- EPPO bulk taxonomy files requiring registered Data Portal access have not been incorporated.
- MURPI weights are scenario assumptions, not empirically calibrated coefficients.
- Crop-area metric choice remains a documented rule that may require crop-family-specific refinement.
- MURPI has not yet been benchmarked against an independent expert decision set.

## 7. Reproducibility
The project contains raw snapshots, acquisition manifests, processing scripts, QA reports, public EPPO validation evidence, Python/R cross-validation, dashboard code, Tableau-ready extracts, figures, Excel outputs and release-candidate packaging.

The established pipeline passed 21/21 orchestrated steps and 9/9 integrity tests. Strict-v2 Python/R validation gives zero score and rank difference across 31 complete cases.

## 8. Next scientific steps
1. Review high-value ambiguous/unmatched crops and refine broad one-to-many mappings only where analytically justified.
2. Benchmark MURPI against independent expert or historical prioritisation decisions.
3. Validate crop-area metric choice per crop family.
4. Extend uncertainty-aware pesticide-use indicators without imputing unreported values.
5. Complete a broader literature/novelty review.
6. Freeze the strict-v2 methodology before journal-specific manuscript formatting and submission.
7. Publish the next release candidate on GitHub and mint a Zenodo DOI only after the public release is stable.


## Data and code availability

The Zenodo archival record for version v0.2.0 has reserved DOI **10.5281/zenodo.25207467**; this DOI should be treated as the public archival citation after final Zenodo publication. The concept DOI for all versions is **10.5281/zenodo.25207466**.

Source code and version-controlled documentation are available at:
https://github.com/marcel-innocentini/european-minor-crops-plant-protection-intelligence

Third-party source data remain subject to their original licensing and access terms; raw datasets are not relicensed by this project.
