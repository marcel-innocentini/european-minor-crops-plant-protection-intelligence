# SCIENTIFIC DECISIONS

## 2026-12-14
1. Treat apro_cp as a statistical domain/family, not as a single data table. Start acquisition with apro_cpsh1 and apro_cpnh1.
2. Keep pesticide sales and pesticide use as separate fact tables; do not infer crop-level use from national sales.
3. Preserve Eurostat flags/status values alongside observations.
4. Use EPPO Codes as preferred taxonomic identifiers when available.
5. EUMUDA grouped priorities are reported needs, not direct measures of incidence, severity or economic loss.
6. No pan-European universal minor-crop threshold will be imposed without a defensible regulatory/methodological basis.
7. MURPI remains experimental until data coverage, sensitivity and benchmark comparisons support it.
8. Raw HTTP responses are preserved before any transformation.

## 2026-12-14 — EUMUDA priority reconciliation
9. Treat the grouped EUMUDA field `prioritytotal` as the authoritative published cross-country priority score. The public detailed table does not reproduce grouped totals by simple 1→4, x→1, 0→0 summation for all crop–pest pairs: 515 of 3,642 pairs differ, despite complete pair coverage. Multiple country×crop×pest records and grouping dimensions contribute to non-equivalence. Detailed records are used for country-level evidence; grouped records are used for official priority ranking. The discrepancy is retained as a QA finding rather than forced into agreement.
