from pathlib import Path

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
repls={
"README.md":[
("Two T2 candidates remain outside strict analyses pending stronger species-level evidence: Kiwis→ATIDE and Blueberries→VACCO. Brassicas (V1000) and Oranges (T1000) are treated as Eurostat statistical groupings with explicit subcategories, not one-to-one taxonomic candidates.",
"Kiwis and Blueberries are classified as broad one-to-many taxonomic labels rather than one-to-one EPPO mappings: EUMUDA contains multiple Actinidia and Vaccinium crop concepts compatible with these broad Eurostat labels. Brassicas (V1000) and Oranges (T1000) are treated as Eurostat statistical groupings with explicit subcategories."),
("Two T2 mappings, nine ambiguous mappings and 58 unmatched potentially individual Eurostat crop categories remain unresolved; Brassicas and Oranges are explicitly classified as aggregate Eurostat groupings.",
"No T2 candidate remains unresolved as a one-to-one mapping: Kiwis and Blueberries are explicitly broad one-to-many labels, while Brassicas and Oranges are Eurostat aggregate groupings. Nine ambiguous mappings and 58 unmatched potentially individual Eurostat crop categories remain unresolved.")
],
"PROJECT_STATUS.md":[
("- Two T2 candidates remain outside strict analyses: ATIDE and VACCO. V1000 Brassicas and T1000 Oranges were reclassified as aggregate Eurostat groupings.",
"- Kiwis and Blueberries are classified as broad one-to-many labels based on multiple Actinidia/Vaccinium concepts in EUMUDA; no single EPPO code is assigned. V1000 Brassicas and T1000 Oranges are aggregate Eurostat groupings."),
("- Further review of two unresolved T2 mappings plus ambiguous/unmatched categories.",
"- Further review of ambiguous/unmatched categories and optional refinement of broad one-to-many crop concepts.")
],
"VALIDATION_REPORT.md":[
("- 2 T2 candidates excluded from strict analyses pending stronger species-level evidence.",
"- Kiwis and Blueberries reclassified as explicit BROAD_ONE_TO_MANY labels based on multiple compatible Actinidia/Vaccinium concepts in EUMUDA; no T2 review case remains."),
("- Two remaining T2 mappings (Kiwis and Blueberries); Brassicas and Oranges are classified as Eurostat aggregates.",
"- No remaining T2 review case. Kiwis and Blueberries are explicit broad one-to-many labels; Brassicas and Oranges are Eurostat aggregates.")
],
"RELEASE_NOTES.md":[
("- 2 remain outside strict analyses pending stronger species-level evidence:\n  - F2200 Kiwis -> ATIDE\n  - F3300 Blueberries -> VACCO",
"- 2 were reclassified as broad one-to-many taxonomic labels rather than one-to-one mappings:\n  - F2200 Kiwis -> multiple Actinidia concepts\n  - F3300 Blueberries -> multiple Vaccinium concepts"),
("- Two T2 mappings remain outside strict analyses pending stronger species-level evidence; Brassicas and Oranges are explicitly treated as aggregate Eurostat groupings.",
"- No T2 review case remains: Kiwis and Blueberries are explicit broad one-to-many labels, while Brassicas and Oranges are aggregate Eurostat groupings.")
],
"PUBLICATION_CHECKLIST.md":[
("- [x] Two unresolved T2 candidates excluded from strict analyses\n- [x] Brassicas and Oranges reclassified as aggregate Eurostat groupings\n- [ ] Expert/controlled review of two remaining T2 plus high-value ambiguous/unmatched mappings",
"- [x] Kiwis and Blueberries reclassified as broad one-to-many labels using EUMUDA multi-taxon evidence\n- [x] Brassicas and Oranges reclassified as aggregate Eurostat groupings\n- [x] No T2 one-to-one candidate remains unresolved\n- [ ] Expert/controlled review of high-value ambiguous/unmatched mappings")
],
"reports/TECHNICAL_REPORT.md":[
("- 2 T2 mappings remain under public-evidence review and are excluded from strict analyses;",
"- 2 broad one-to-many labels (Kiwis and Blueberries) are explicitly excluded from one-to-one mapping;"),
("Excluding two unresolved broad-label T2 candidates plus two Eurostat aggregate groupings removes 1,020 integrated rows",
"Excluding two broad one-to-many labels plus two Eurostat aggregate groupings removes 1,020 integrated rows"),
("1. Review the two remaining T2 public-evidence cases and nine ambiguous mappings.",
"1. Review high-value ambiguous/unmatched mappings and refine broad one-to-many crop concepts only where needed.")
],
"manuscript/MANUSCRIPT_DRAFT.md":[
("Two T2 cases remain outside strict analyses pending stronger species-level evidence:\n- Kiwis -> ATIDE;\n- Blueberries -> VACCO.",
"Two broad Eurostat crop labels were instead classified as one-to-many taxonomic concepts using EUMUDA evidence: Kiwis spans multiple Actinidia concepts (including ATIDE, ATICH and ATIAR), while Blueberries spans multiple Vaccinium concepts (including VACCO and VACAN). Neither receives a single EPPO code."),
("Excluding two unresolved broad-label T2 candidates and two Eurostat aggregate groupings removes 1,020 rows",
"Excluding two broad one-to-many labels and two Eurostat aggregate groupings removes 1,020 rows"),
("- Two T2 crop mappings remain outside strict analyses pending stronger species-level evidence; Brassicas and Oranges are treated as Eurostat aggregates rather than unresolved one-to-one mappings.",
"- Kiwis and Blueberries are explicit broad one-to-many labels and receive no single EPPO code; Brassicas and Oranges are Eurostat aggregates."),
("1. Resolve the two remaining T2 public-evidence cases and high-value ambiguous/unmatched crops.",
"1. Review high-value ambiguous/unmatched crops and refine broad one-to-many mappings only where analytically justified.")
],
"docs/MUCFDA2027_APPLICATION_READINESS.md":[
("- [x] Two T2 mappings remain outside strict analyses pending stronger species-level evidence; Brassicas and Oranges are treated as Eurostat aggregates.",
"- [x] No T2 one-to-one case remains unresolved: Kiwis/Blueberries are explicit broad one-to-many labels; Brassicas/Oranges are Eurostat aggregates.")
],
"reports/TECHNICAL_REPORT_FINAL.html":[
("<tr><td>T2 still under review</td><td>2</td><td>Kiwis and Blueberries; excluded from the strict analytical set.</td></tr>",
"<tr><td>Broad one-to-many labels</td><td>2</td><td>Kiwis and Blueberries; multiple Actinidia/Vaccinium concepts, so no single EPPO code assigned.</td></tr>"),
("Excluding two unresolved broad-label T2 candidates plus two Eurostat aggregate groupings removes 1,020 rows",
"Excluding two broad one-to-many labels plus two Eurostat aggregate groupings removes 1,020 rows"),
("18 T2 mappings were validated against public EPPO pages; Kiwis and Blueberries remain under review, while Brassicas and Oranges are treated as Eurostat aggregates.",
"18 T2 mappings were validated against public EPPO pages; Kiwis and Blueberries are classified as broad one-to-many labels, while Brassicas and Oranges are Eurostat aggregates.")
],
"docs/MUCFDA2027_PROJECT_EVIDENCE_ONE_PAGE.html":[
("Kept Kiwis/Blueberries under review; reclassified Brassicas/Oranges as statistical aggregates.",
"Classified Kiwis/Blueberries as broad one-to-many labels; Brassicas/Oranges as statistical aggregates.")
]
}

failed=[]
for rel,pairs in repls.items():
    p=ROOT/rel
    text=p.read_text(encoding="utf-8")
    original=text
    for old,new in pairs:
        if old not in text:
            failed.append((rel,old[:80]))
        else:
            text=text.replace(old,new,1)
    if text!=original:
        p.write_text(text,encoding="utf-8")

print("FAILED",len(failed))
for f,o in failed:
    print(f,o)
