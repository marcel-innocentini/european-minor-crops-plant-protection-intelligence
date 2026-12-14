from pathlib import Path
import pandas as pd
import json
import sys

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
fail=[]

def check(name, cond, detail=""):
    status="PASS" if cond else "FAIL"
    print(f"{status}: {name}" + (f" — {detail}" if detail else ""))
    if not cond:
        fail.append(name)

# Core raw and processed files
required=[
"data/raw/eurostat/apro_cpsh1_full.tsv",
"data/raw/eurostat/apro_cpnh1_full.tsv",
"data/raw/eurostat/aei_fm_salpest09_full.tsv",
"data/raw/eurostat/aei_pestuse_full.tsv",
"data/interim/eumuda_detailed_public.csv",
"data/interim/eumuda_grouped_public.csv",
"data/interim/eumuda_minor_major_crops.csv",
"data/processed/eurostat_eppo_crosswalk_classified.csv",
"data/processed/murpi_v0_exact_crosswalk.csv",
"dashboard/index.html",
"manuscript/manuscript_draft.md",
"reports/technical_report_draft.md",
]
for rel in required:
    check("file exists "+rel,(ROOT/rel).exists())

d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
cw=pd.read_csv(ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv",dtype=str,keep_default_na=False)
murpi=pd.read_csv(ROOT/"data/processed/murpi_v0_exact_crosswalk.csv")
vr=pd.read_csv(ROOT/"data/metadata/murpi_v0_python_r_validation.csv")

check("EUMUDA detailed count",len(d)==6919,str(len(d)))
check("EUMUDA need IDs unique",d["id_use_crop"].nunique()==6919,str(d["id_use_crop"].nunique()))
check("EUMUDA grouped count",len(g)==3873,str(len(g)))
check("EUMUDA grouped unique pair count",g[["code_crop","code_pest"]].drop_duplicates().shape[0]==3642)
check("EUMUDA minor-major count",len(m)==4838)
check("Eurostat crosswalk has 216 categories",len(cw)==216,str(len(cw)))
check("No aggregate category published as direct EPPO",not ((cw["mapping_tier"]=="AGGREGATE_NO_DIRECT_EPPO") & (cw["publication_eligible_without_review"].str.lower()=="true")).any())
check("Exact strict mappings count",(cw["mapping_tier"]=="T1_EXACT_UNIQUE").sum()==21)
check("MURPI missing areas remain NA",murpi.loc[~murpi["area_data_available"].astype(bool),"total_area_thousand_ha_2024"].isna().all())
check("MURPI complete cases",murpi["murpi_v0_complete_case"].astype(bool).sum()==16)
maxdiff=float(vr.loc[vr["metric"]=="max_abs_score_difference","value"].iloc[0])
rankdiff=float(vr.loc[vr["metric"]=="max_abs_rank_difference","value"].iloc[0])
check("Python-R score agreement",maxdiff < 1e-12,str(maxdiff))
check("Python-R rank agreement",rankdiff==0,str(rankdiff))

html=(ROOT/"dashboard/index.html").read_text(encoding="utf-8")
check("Dashboard embeds full detailed dataset",html.count('"id_use_crop"')>=6919)
check("Dashboard filter controls present",all(x in html for x in ['id="country"','id="crop"','id="pest"','id="function"','id="priority"','id="year"']))
check("Dashboard source disclaimer present","not an official MUCF or EPPO product" in html)

out=ROOT/"logs/smoke_test_results.txt"
out.write_text("\n".join([f"failures={len(fail)}"]+fail),encoding="utf-8")
print("\nTOTAL FAILURES",len(fail))
sys.exit(1 if fail else 0)
