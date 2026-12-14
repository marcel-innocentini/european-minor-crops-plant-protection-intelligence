# Release notes

## v0.2.0 - strict-v2 public release

Status: publicly released on 2026-12-14.

- GitHub release: https://github.com/marcel-innocentini/european-minor-crops-plant-protection-intelligence/releases/tag/v0.2.0
- Reserved version DOI: https://doi.org/10.5281/zenodo.25207467
- Reserved concept DOI: https://doi.org/10.5281/zenodo.25207466
- Zenodo record publication: pending final Publish confirmation

### Major change
This candidate supersedes the local v0.1.0 candidate as the preferred release package. The main analytical path no longer accepts all singular/plural Eurostat-to-EPPO candidates automatically.

All 22 T2 candidates were checked against public EPPO Global Database pages:
- 18 were promoted after direct English common-name support;
- 2 were reclassified as broad one-to-many taxonomic labels rather than one-to-one mappings:
  - F2200 Kiwis -> multiple Actinidia concepts
  - F3300 Blueberries -> multiple Vaccinium concepts
- 2 were reclassified as Eurostat statistical groupings rather than one-to-one taxonomic candidates:
  - V1000 Brassicas
  - T1000 Oranges

The strict-v2 analytical set therefore uses 39 validated mappings: 21 T1 exact deterministic + 18 T2 public-EPPO validated.

### Included
- Reproducible acquisition scripts for public Eurostat/EUMUDA/EPPO validation sources.
- Deterministic Eurostat normalization.
- Strict-v2 Eurostat-to-EPPO crosswalk and public validation evidence.
- EUMUDA priority reconciliation QA.
- Minor/Major qualifier-conflict handling.
- Strict-v2 crop-country-year integration.
- Official EUMUDA crop priority profile.
- Crop-pest network.
- Country similarity exploratory clustering.
- Balanced-panel crop-area trends.
- Strict-v2 experimental MURPI with scenario sensitivity.
- Legacy 43-mapping MURPI retained only for sensitivity comparison where useful.
- Independent Python/R strict-v2 MURPI validation.
- Tableau-ready extracts.
- Static interactive dashboard.
- 300-dpi publication figures regenerated using validated mappings where applicable.
- Updated manuscript and technical report.
- Automated integrity tests and end-to-end runner.

### Strict-v2 validation
- Validated Eurostat-to-EPPO mappings: 39.
- Integrated crop-country-year rows: 9,132.
- Rows with reported top-class pesticide-use kg evidence: 187.
- MURPI complete cases: 31.
- Python/R MURPI maximum absolute score difference: 0.
- Python/R MURPI maximum rank difference: 0.
- Compared with the prior 43-mapping sensitivity model:
  - 31 common complete cases;
  - median absolute rank movement: 1;
  - maximum absolute rank movement: 4.
- Established end-to-end runner: 21/21 passed.
- Established unit/integrity tests: 9/9 passed.
- Four normalized Eurostat gzip outputs previously verified byte-deterministic across repeated runs.

### Known limitations
- No T2 review case remains: Kiwis and Blueberries are explicit broad one-to-many labels, while Brassicas and Oranges are aggregate Eurostat groupings.
- Nine ambiguous and 58 unmatched potentially individual Eurostat crop categories remain unresolved.
- MURPI is experimental and not an official MUCF/EPPO metric.
- MURPI has not yet been benchmarked against an independent expert decision set.
- Country clustering is weak (best mean silhouette approximately 0.045).
- Pesticide-use reporting is sparse and non-random.
- Native Tableau workbook is not provided because Tableau is not installed/tested on the development device.
- Raw/third-party data are governed by their original licences and are not relicensed under MIT.
- Zenodo version DOI reserved: 10.5281/zenodo.25207467; record publication pending.

## v0.1.0 - superseded local candidate
The earlier candidate used 43 operational crop mappings (T1 plus all T2 candidates). It is retained locally for reproducibility/sensitivity comparison but should not be used as the preferred public release.
