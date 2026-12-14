# European Minor Crops & Plant Protection Data Intelligence

Reproducible integration and analytical framework for public European minor-use, crop-production and pesticide-use evidence.

**Status:** v0.2.0 strict-v2 public GitHub release — Zenodo record prepared; publication pending.

**Version DOI:** https://doi.org/10.5281/zenodo.25207467  
**Concept DOI (all versions):** https://doi.org/10.5281/zenodo.25207466

## Current evidence base

| Evidence | Validated snapshot |
|---|---:|
| Eurostat reported observations | 924,012 |
| EUMUDA individual needs | 6,919 |
| EUMUDA grouped rows | 3,873 |
| EUMUDA crop codes | 319 |
| EUMUDA pest/target codes | 1,272 |
| Countries with detailed needs | 26 |
| Minor/Major Crop records | 4,838 |
| Crop-pest network edges | 3,642 |
| Published EUMUDA priority points | 10,062 |
| Strict-v2 validated Eurostat→EPPO mappings | 39 |
| Strict-v2 integrated crop-country-year rows | 9,132 |
| Complete strict-v2 MURPI cases | 31 |

## Strict-v2 taxonomic governance

Of 216 Eurostat crop categories, 108 are aggregate/composite and receive no forced single EPPO code after explicit grouping review. The strict analytical path contains 39 evidence-supported mappings: 21 deterministic T1 exact matches plus 18 T2 singular/plural candidates validated against public EPPO Global Database English common names. Kiwis and Blueberries are classified as broad one-to-many taxonomic labels rather than one-to-one EPPO mappings: EUMUDA contains multiple Actinidia and Vaccinium crop concepts compatible with these broad Eurostat labels. Brassicas (V1000) and Oranges (T1000) are treated as Eurostat statistical groupings with explicit subcategories. Nine ambiguous and 58 unmatched potentially individual categories remain explicit review cases.

The former 43-mapping operational set is retained only for sensitivity comparison.

## Main analytical outputs

### Official EUMUDA priority profile
Highest published crop-level totals in the current public grouped snapshot include carrot 373; strawberry 352; terrestrial ornamental plants 348; onion 339; hop 321; raspberry 302; apple 294; white cabbage 267; cucumber 265; tomato 232.

### Crop-pest network
The bipartite network contains 3,642 unique crop-pest edges. Highest pest weighted-priority hubs include Drosophila suzukii (334 points), Tetranychus urticae (248), Botrytis cinerea (192), Delia radicum (185), and Thrips tabaci (163).

### Experimental MURPI — strict-v2
MURPI is a transparent experimental ranking aid, not an official EPPO/MUCF metric. Five components are used: published grouped priority percentile, reporting-country spread percentile, pest-diversity percentile, reported minor-crop share, and log-scaled Eurostat area percentile. Pesticide-use quantity is not scored because reporting is sparse and non-random; it remains a separate coverage/context field.

Strict-v2 has 32 validated crops in the area/profile intersection and 31 complete cases. Equal-weight top five: carrot, raspberry, apple, pear, spinach. Python and R reproduce strict-v2 scores and ranks exactly. Relative to the former 43-mapping model, the 31 common complete cases have median absolute rank movement of 1 and maximum of 4.

### Balanced-panel crop trends
Selected descriptive trends restricted to validated crop mappings: garlic +8.95%/year (R² 0.603); hemp +8.95% (R² 0.829); avocado +7.61% (R² 0.868); hop +1.06% (R² 0.584); tobacco −2.47% (R² 0.126, weak fit and not interpreted as robust decline).

### Negative result worth retaining
Country clustering based on Jaccard similarity is weak: the best mean silhouette is approximately 0.045. The project therefore does not present these clusters as stable natural regions.

## Reproducibility

- End-to-end orchestrator: **21/21 passed**.
- Established integrity/unit tests: **9/9 passed**.
- Strict-v2 Python ↔ R MURPI: **31/31 cases; score/rank difference 0**.
- Normalized Eurostat gzip outputs previously reproduced identical SHA-256 values across consecutive full runs.
- Dashboard tested in Microsoft Edge headless.
- Final 9-page technical-report PDF rendered with Ghostscript for visual QA.

## Data-governance rules

- Raw inputs are immutable.
- Missing/confidential/suppressed observations are never changed to zero.
- Sales, use, treated area and application frequency remain distinct concepts.
- Statistical crop aggregates do not receive a forced one-to-one taxonomic code.
- Name-based mappings require explicit evidence status; unresolved candidates remain outside strict analyses.
- Third-party data retain their original terms. See DATA_LICENSES.md.

## Key outputs

- manuscript/MANUSCRIPT_DRAFT.md
- reports/TECHNICAL_REPORT.md
- reports/TECHNICAL_REPORT_FINAL.pdf
- dashboard/index.html
- data/processed/eurostat_eppo_crosswalk_v2.csv
- data/processed/integrated_crop_country_year_validated_v2_2019_2024.csv
- data/processed/murpi_validated_v2_ranked_complete_cases.csv
- figures/fig01_eumuda_crop_priority.png
- figures/fig02_murpi_area_priority.png
- figures/fig03_pest_network_hubs.png
- figures/fig04_area_trend_index.png

## Limitations

This is an independent analysis of public data and is not an official EPPO/MUCF product. EUMUDA is a submitted-needs system rather than an epidemiological census. Pesticide-use reporting is structurally sparse. No T2 candidate remains unresolved as a one-to-one mapping: Kiwis and Blueberries are explicitly broad one-to-many labels, while Brassicas and Oranges are Eurostat aggregate groupings. Nine ambiguous mappings and 58 unmatched potentially individual Eurostat crop categories remain unresolved. MURPI weights are analytical assumptions and the index has not yet been benchmarked against an independent expert decision set. Novelty claims remain conservative pending broader review.

## Licence and citation

Original code and project documentation: MIT. Third-party data: original terms apply. Citation metadata: CITATION.cff.

The reserved Zenodo DOI for **v0.2.0** is **10.5281/zenodo.25207467**; it becomes the public archival citation once the Zenodo record is published.  
For the evolving project across all versions, use concept DOI **10.5281/zenodo.25207466**.
