# VALIDATION REPORT

Updated: 2026-12-14
Status: strict-v2 analytical path validated for current public-data scope.

## Acquisition
PASS
- Raw source snapshots stored.
- SHA-256 digests generated.
- Source URLs and retrieval timestamps logged.
- Full Eurostat SDMX/TSV downloads acquired.
- Public EUMUDA endpoints acquired without authentication bypass.
- Public EPPO taxon pages acquired for all 22 T2 validation candidates.

## Eurostat normalization
PASS
- APRO_CPSH1: 389,932 observed cells.
- APRO_CPNH1: 372,817 observed cells.
- AEI_FM_SALPEST09: 37,696 observed cells.
- AEI_PESTUSE: 123,567 observed cells.
- Missing/suppressed cells remain missing.
- Source status flags retained.
- Wide-to-long outputs generated reproducibly.

## EUMUDA
PASS WITH DOCUMENTED SOURCE-VIEW DIFFERENCE
- Detailed needs: 6,919 unique IDs.
- Grouped rows: 3,873.
- Unique crop-pest pairs: 3,642 in both detailed and grouped universes.
- Minor/major crop-status rows: 4,838.
- Detailed priority reconstruction: 10,463.
- Grouped published prioritytotal: 10,062.
- 515 crop-pest pairs differ numerically.
Decision: grouped published prioritytotal is authoritative for grouped priority analyses; detailed data remain authoritative for record-level/country-level audit.

## Taxonomic crosswalk
PASS FOR STRICT-V2 SET
- 216 Eurostat crop categories classified.
- 108 aggregate/composite categories blocked from one-code assignment after explicit grouping review.
- 21 T1 exact unique mappings validated.
- 22 T2 candidates checked against public EPPO Global Database pages.
- 18 T2 candidates promoted based on direct English common-name evidence.
- Kiwis and Blueberries reclassified as explicit BROAD_ONE_TO_MANY labels based on multiple compatible Actinidia/Vaccinium concepts in EUMUDA; no T2 review case remains.
- Strict-v2 validated mappings: 39.
- Brassicas and Oranges are explicitly treated as Eurostat aggregate groupings rather than unresolved one-to-one mappings.
- 9 ambiguous and 58 unmatched potentially individual categories remain explicit unresolved cases.

## Strict-v2 integration
PASS
- Validated mappings: 39.
- Integrated rows: 9,132.
- Area observed: 7,628.
- Rows with any reported top-class pesticide-use kg quantity: 187.
- Rows with EUMUDA crop status: 3,192.
- No missing pesticide-use value is interpreted as zero.
- Only top-level pesticide classes are combined to avoid hierarchy double-counting.

## MURPI strict-v2
PASS AS EXPERIMENTAL PROTOTYPE
- 32 validated crops enter the area/profile intersection.
- 31 complete cases.
- Python/R score comparison: maximum absolute difference 0.
- Python/R rank comparison: maximum difference 0.
- Old 43-mapping vs strict-v2 common complete cases: 31.
- Median absolute rank change: 1.
- Maximum absolute rank change: 4.
- Four former complete cases excluded because mapping evidence remains insufficient.

## Country clustering
PASS AS EXPLORATORY NEGATIVE RESULT
- Best tested solution: k=5.
- Mean silhouette approximately 0.045.
Decision: no strong natural grouping is inferred.

## Balanced-panel trends
PASS FOR DESCRIPTIVE USE
- Stable-country panel methodology used to reduce reporting-entry bias.
- Trend slopes accompanied by R2.
- Low-fit trends are not promoted as robust.

## Dashboard
PASS
- Full 6,919-record detailed EUMUDA dataset embedded.
- Filter controls present.
- Microsoft Edge headless executes the dashboard JavaScript.
- Initial KPI render validated.
- Source disclaimer present.

## Established pipeline checks
PASS
- End-to-end orchestrator: 21/21.
- Automated integrity/unit tests: 9/9.
- Deterministic normalized gzip outputs previously verified by repeated SHA-256 comparison.

## Not yet validated / deliberately pending
- Native Tableau workbook: Tableau software not installed.
- T2 one-to-one review queue = 0. Kiwis and Blueberries are explicit broad one-to-many labels; Brassicas and Oranges are Eurostat aggregates.
- Nine ambiguous and 58 unmatched individual categories.
- Independent expert benchmark for MURPI.
- Journal-specific final manuscript DOCX/PDF.
- Public GitHub release.
- Zenodo DOI.
