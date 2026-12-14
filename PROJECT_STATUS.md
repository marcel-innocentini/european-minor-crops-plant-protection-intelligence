# PROJECT STATUS

Updated: 2026-12-14
Preferred analytical version: **v0.2.0 strict-v2 public release**

## Analytical core
COMPLETE for the current public-data scope.

### Sources and normalization
- Four official Eurostat datasets acquired, checksummed and normalized.
- Total reported Eurostat observations: 924,012.
- EUMUDA public sources acquired: 6,919 individual needs, 3,873 grouped rows and 4,838 Minor/Major Crop status rows.
- Raw snapshots, UTC retrieval metadata and SHA-256 provenance retained.
- Missing/suppressed observations and source flags preserved.

### Taxonomic governance
- 216 Eurostat crop categories classified.
- 108 aggregate/composite categories blocked from single-code EPPO mapping after explicit grouping review.
- 21 T1 exact mappings validated deterministically.
- All 22 T2 candidates checked against public EPPO Global Database pages.
- 18 T2 candidates promoted by direct English common-name evidence.
- Kiwis and Blueberries are classified as broad one-to-many labels based on multiple Actinidia/Vaccinium concepts in EUMUDA; no single EPPO code is assigned. V1000 Brassicas and T1000 Oranges are aggregate Eurostat groupings.
- Strict-v2 validated mappings: 39.
- Nine ambiguous and 58 unmatched potentially individual categories remain explicit review cases.

### Strict-v2 integration
- Integrated crop-country-year rows: 9,132.
- Area observations: 7,628.
- Rows with any reported top-level pesticide-use kg evidence: 187.
- Rows linked to EUMUDA crop status: 3,192.
- Prior 43-mapping sensitivity set retained for comparison only.

### MURPI strict-v2
- 32 validated crops enter the area/profile intersection.
- 31 complete MURPI cases.
- Python/R score difference: 0.
- Python/R rank difference: 0.
- Relative to the former 43-mapping sensitivity model: median absolute rank movement 1; maximum 4.

### Other analysis
- Official grouped EUMUDA crop priority profile complete.
- Crop-pest network complete.
- Country similarity/clustering complete; weak silhouette (~0.045) reported as a negative result.
- Balanced-panel crop-area trends complete.
- Pesticide-use coverage audit complete.
- Minor/Major qualifier-conflict audit complete.
- Tableau-ready extracts complete.
- Interactive dashboard complete and browser-tested.
- Four publication figures regenerated using validated mappings where applicable.

## Reproducibility and QA
- Established end-to-end orchestrator: 21/21 passed.
- Established integrity/unit tests: 9/9 passed.
- Deterministic normalized Eurostat gzip outputs previously verified by repeated SHA-256.
- Final technical-report PDF: 9 pages.
- Key PDF pages visually inspected after Ghostscript rendering.
- One-page MUCFDA2027 project evidence sheet generated.

## Deliverables
- README and governance documentation aligned to strict-v2.
- Scientific manuscript draft aligned to strict-v2.
- Technical report Markdown aligned to strict-v2.
- Final formatted 9-page technical-report PDF aligned to strict-v2.
- One-page candidate evidence sheet.
- Static dashboard.
- Tableau-ready extracts.
- Professional Excel delivery artefact.
- Release notes and CITATION.cff aligned to v0.2.0.

## Local release governance
The v0.1.0 local candidate is superseded.

The v0.2.0 strict-v2 build/validation procedure is operational. The archive checksum is intentionally maintained only in the external release manifest so that package contents do not contain a self-referential archive hash.

## Public release status
- Public GitHub repository: published.
- Tagged GitHub release: v0.2.0 published.
- Zenodo archive: record prepared; final publication pending.
- Reserved version DOI: 10.5281/zenodo.25207467.
- Reserved concept DOI (all versions): 10.5281/zenodo.25207466.

## Deliberately pending
- Native Tableau workbook validation (Tableau not installed).
- Independent expert benchmark for MURPI.
- Journal-specific final manuscript formatting/submission.
- Further review of ambiguous/unmatched categories and optional refinement of broad one-to-many crop concepts.

## Environment
- R 4.3.3 operational.
- QGIS Python 3.9.5 operational with pandas/numpy.
- Microsoft Edge headless operational.
- Ghostscript operational for PDF rendering.
- Git not installed/in PATH.
- Tableau not installed.
- Standalone pip environment limited by QGIS-embedded Python SSL DLL loading.
