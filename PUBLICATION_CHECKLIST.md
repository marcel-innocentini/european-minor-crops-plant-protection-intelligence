# PUBLICATION CHECKLIST

Updated: 2026-12-14
Preferred analytical version: **v0.2.0 strict-v2 public release**

## Data governance
- [x] Official source endpoints documented
- [x] Raw acquisition snapshots preserved
- [x] SHA-256 provenance recorded
- [x] Source licences/reuse notes documented
- [x] Missing/suppressed data policy documented
- [x] EUMUDA public vs restricted access boundary respected
- [x] Aggregate Eurostat categories blocked from forced EPPO mapping
- [x] All 22 T2 candidates checked against public EPPO Global Database pages
- [x] 18 T2 candidates promoted with direct English common-name evidence
- [x] Kiwis and Blueberries reclassified as broad one-to-many labels using EUMUDA multi-taxon evidence
- [x] Brassicas and Oranges reclassified as aggregate Eurostat groupings
- [x] No T2 one-to-one candidate remains unresolved
- [ ] Expert/controlled review of high-value ambiguous/unmatched mappings

## Reproducibility
- [x] Python ETL operational
- [x] R analytical validation operational
- [x] 21/21 established pipeline steps passed
- [x] 9/9 established automated tests passed
- [x] Strict-v2 Python/R MURPI equivalence: 31/31; score/rank difference 0
- [x] Deterministic gzip outputs verified by repeated SHA-256
- [x] Full run log saved

## Scientific analysis
- [x] Eurostat completeness/flags audit
- [x] EUMUDA detailed/grouped reconciliation audit
- [x] Minor/Major qualifier-conflict audit
- [x] Official grouped priority profile
- [x] Crop-pest network
- [x] Country similarity/clustering with silhouette evaluation
- [x] Balanced-panel area trends
- [x] Strict-v2 experimental MURPI
- [x] Sensitivity comparison with former 43-mapping model
- [x] Pesticide-use coverage audit
- [ ] Expert benchmark of MURPI against independent decisions/historical project selection

## Outputs
- [x] Strict-v2 processed CSV products
- [x] Tableau-ready extracts
- [x] Static interactive dashboard
- [x] Four 300-dpi publication figures
- [x] Scientific manuscript draft aligned to strict-v2
- [x] Technical report Markdown aligned to strict-v2
- [x] Final formatted 9-page PDF technical report aligned to strict-v2
- [x] PDF visually QA'd after Ghostscript rendering
- [x] Professional Excel workbook regenerated with strict-v2 MURPI as the main ranking and formula scan passed
- [ ] Native Tableau workbook validation
- [ ] Final journal-formatted manuscript PDF/DOCX

## Public release
- [x] Public GitHub repository
- [x] Repository licence and CITATION.cff prepared locally
- [x] Tagged public release v0.2.0
- [x] Local strict-v2 release build/validation procedure passed
- [x] External SHA-256 manifest procedure implemented
- [ ] Zenodo archive — record prepared; final Publish pending
- [x] Zenodo version DOI reserved: 10.5281/zenodo.25207467

## Candidate package
- [x] Requirement-to-project evidence structure
- [x] Final one-page project evidence summary
- [x] Application readiness/eligibility checklist
- [ ] CV tailored to MUCFDA2027
- [ ] Motivation/cover letter tailored to MUCFDA2027
