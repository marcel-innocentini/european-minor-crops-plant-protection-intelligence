# MUCFDA2027 — Application Readiness Checklist

Updated: 2026-12-14

## 1. Technical evidence — ready
- [x] Independent project aligned to heterogeneous agricultural/minor-use data integration.
- [x] Four official Eurostat datasets acquired and normalized.
- [x] Public EUMUDA detailed, grouped and Minor/Major Crop datasets acquired.
- [x] Strict-v2 Eurostat→EPPO crosswalk: 39 validated mappings.
- [x] Data QA/QC, source provenance and missingness policies documented.
- [x] Python ETL and analytical scripts implemented.
- [x] Independent R validation implemented.
- [x] 21/21 established pipeline steps passed.
- [x] 9/9 established integrity/unit tests passed.
- [x] Strict-v2 MURPI: 31 complete cases; Python/R scores and ranks identical.
- [x] Country profiles, crop-pest network, balanced-panel trends and sensitivity analyses produced.
- [x] Dashboard tested in a browser.
- [x] Tableau-ready extracts produced.
- [x] Professional Excel delivery artefact produced.
- [x] Four 300-dpi publication figures produced.
- [x] Scientific manuscript draft produced.
- [x] Final 9-page technical-report PDF produced and visually QA'd.
- [x] One-page project evidence sheet produced.

## 2. Release package — locally ready
- [x] MIT licence for original code/docs.
- [x] Third-party data licence/reuse notes separated from code licence.
- [x] CITATION.cff prepared.
- [x] Release build and validation scripts implemented.
- [x] Strict-v2 required-file validation implemented.
- [ ] Public GitHub repository — pending external repository creation.
- [ ] Public tagged GitHub release — pending repository.
- [ ] Zenodo archive and DOI — only after stable public release.
- [ ] Native Tableau workbook — not claimed because Tableau is not installed/tested on the development device.

## 3. Scientific caveats to preserve in application/interview
- [x] MURPI must be described as experimental, not an official MUCF/EPPO metric.
- [x] Missing pesticide-use observations are not zeros.
- [x] National pesticide sales are not allocated directly to crops.
- [x] EUMUDA grouped prioritytotal is used directly for grouped ranking because it does not equal a simple reconstruction from the detailed view.
- [x] Weak country clustering is retained as a negative result.
- [x] No T2 one-to-one case remains unresolved: Kiwis/Blueberries are explicit broad one-to-many labels; Brassicas/Oranges are Eurostat aggregates.
- [x] No claim of atmospheric, biological or regulatory causation is made from reporting counts alone.

## 4. Vacancy eligibility — must be checked independently
Technical completion of this project does **not** establish formal eligibility for MUCFDA2027.

Before submission, verify against the official vacancy:
- [ ] Citizenship/nationality condition is satisfied and documentary proof is available.
- [ ] Degree/education requirement is documented.
- [ ] Required language proficiency can be evidenced honestly.
- [ ] Any requested work-authorisation or residence documentation is available if applicable.
- [ ] Application is submitted before the official deadline and time zone.
- [ ] Any requested references/contact details are real and contactable.

Do not state EU/EFTA/UK citizenship, work authorisation or any other formal eligibility condition unless it is factually established at submission time.

## 5. Suggested application attachments/evidence
1. Tailored CV.
2. Tailored motivation/cover letter.
3. MUCFDA2027_PROJECT_EVIDENCE_ONE_PAGE.pdf.
4. Link to public repository once created.
5. Link/DOI to Zenodo only after a real deposit exists.
6. Technical report only if the application system or recruiter permits supplementary material.

## 6. Interview-ready evidence statements
- “I built a reproducible integration layer across official Eurostat statistics, public EUMUDA needs/status data and EPPO-coded taxonomy.”
- “I explicitly separated missingness from zero and blocked aggregate statistical crop categories from false one-to-one taxonomic mapping.”
- “I validated the strict mapping layer against public EPPO evidence and excluded unresolved cases instead of forcing coverage.”
- “I independently reproduced the strict-v2 multicriteria ranking in Python and R with zero score and rank difference.”
- “I retained weak clustering as a negative result rather than over-interpreting it.”
