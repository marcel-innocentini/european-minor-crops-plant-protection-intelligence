# Executive Summary — European Minor Crops & Plant Protection Data Intelligence

The project now integrates official European agricultural statistics with public minor-use plant-protection data in a reproducible pipeline.

## What has been built
- Four complete Eurostat source datasets acquired and normalised.
- Three public EUMUDA products acquired: individual needs, grouped needs and country-level minor/major crop status.
- Taxonomic crosswalk framework separating exact mappings, review candidates and statistical aggregates.
- Country profiles and crop–pest network tables.
- Experimental MURPI v0 prioritisation framework with sensitivity analysis.
- Independent Python/R validation.
- Functional standalone web dashboard.
- Tableau-ready extracts.
- Source catalogue, licences, scientific decisions and QA logs.

## Key data scale
- 924,012 observed Eurostat cells across the four primary datasets.
- 6,919 EUMUDA individual needs.
- 3,642 unique crop–pest pairs.
- 319 crop EPPO codes.
- 1,272 pest/target EPPO codes.
- 26 countries in the detailed needs view.

## Key scientific finding
The main challenge is semantic interoperability, not data download. More than 100 Eurostat crop categories are aggregates that should not be assigned a single EPPO code. The strict analytical workflow therefore prioritises validity over artificial coverage.

A second important finding is that the current EUMUDA grouped priority totals are not a simple sum of the detailed records. The project preserves both layers and treats the grouped published value as authoritative for group-level ranking.

## MURPI v0
The experimental index currently ranks only strict complete cases and is explicitly not presented as an official MUCF indicator. Python and R reproduce the same ranking. Sensitivity testing shows moderate, measurable rank movement rather than hidden weight dependence.

## Professional relevance
The implemented evidence directly demonstrates:
- acquisition and integration of heterogeneous European datasets;
- Python and R processing;
- data cleaning and QA/QC;
- crop/pesticide statistics interpretation;
- EPPO-code-aware data harmonisation;
- quantitative prioritisation;
- dashboard construction;
- reproducible technical documentation.
