from pathlib import Path
import pandas as pd
import shutil

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
TAB=ROOT/"tableau"
TAB.mkdir(parents=True,exist_ok=True)

copies={
 ROOT/"data/processed/murpi_experimental_ranked_complete_cases.csv":TAB/"murpi_rank.csv",
 ROOT/"data/processed/eumuda_official_grouped_crop_profile.csv":TAB/"eumuda_crop_priority_profile.csv",
 ROOT/"data/processed/crop_area_trends_2010_2024_balanced_panel.csv":TAB/"crop_area_trends.csv",
 ROOT/"data/processed/crop_pest_network_edges.csv":TAB/"crop_pest_network_edges.csv",
 ROOT/"data/processed/integrated_crop_country_year_2019_2024.csv":TAB/"integrated_crop_country_year.csv",
}
for src,dst in copies.items():
    shutil.copyfile(src,dst)

d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
country=d.groupby(["isocountry","country_name"],as_index=False).agg(
    reported_needs=("id_use_crop","nunique"),
    unique_crops=("code_crop","nunique"),
    unique_pests=("code_pest","nunique"),
    top50_priorities=("priority",lambda s:(s=="1").sum()),
    lower_priorities=("priority",lambda s:(s=="x").sum()),
)
country.to_csv(TAB/"country_need_summary.csv",index=False)

print("Tableau exports:")
for p in sorted(TAB.glob("*.csv")):
    print(p.name,p.stat().st_size)
