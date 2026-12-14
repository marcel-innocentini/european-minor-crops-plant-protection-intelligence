from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
OUT=ROOT/"excel"
OUT.mkdir(exist_ok=True)

m=pd.read_csv(ROOT/"data/processed/murpi_experimental_ranked_complete_cases.csv")
mcols=["eppo_crop_code","crop_name","MURPI_equal5_rank","MURPI_equal5",
       "MURPI_need_heavy","MURPI_scale_balanced","official_priority_points",
       "member_countries_count","unique_pests","minor_share_reported",
       "median_annual_reported_area_ha","pesticide_use_data_coverage_share"]
m[mcols].sort_values("MURPI_equal5_rank").to_csv(OUT/"murpi_export.csv",index=False)

p=pd.read_csv(ROOT/"data/processed/eumuda_official_top50_crops.csv")
pcols=["official_points_rank","code_crop","crop_name","official_priority_points",
       "member_countries_count","unique_pests","minor_share_reported",
       "top_pair_pest_code","top_pair_pest_name","top_pair_points"]
p[pcols].to_csv(OUT/"priority_export.csv",index=False)

t=pd.read_csv(ROOT/"data/processed/crop_area_trends_2010_2024_balanced_panel.csv")
tcols=["eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier",
       "stable_countries","annual_area_change_pct","trend_r2","trend_class",
       "balanced_area_first_ha","balanced_area_last_ha"]
t[tcols].to_csv(OUT/"trends_export.csv",index=False)

c=pd.read_csv(ROOT/"tableau/country_need_summary.csv")
c.to_csv(OUT/"countries_export.csv",index=False)

qa=pd.DataFrame([
["Eurostat reported observations",924012,"Four official datasets"],
["EUMUDA individual needs",6919,"Public detailed Table of Needs"],
["EUMUDA grouped rows",3873,"Public grouped Table of Needs"],
["EUMUDA crop codes",319,"Detailed needs"],
["EUMUDA pest codes",1272,"Detailed needs"],
["Countries with detailed needs",26,"Detailed needs"],
["Minor/Major records",4838,"Public Minor/Major Crops"],
["Official grouped priority points",10062,"Sum of published prioritytotal"],
["Network edges",3642,"Unique crop-pest pairs"],
["MURPI complete cases",35,"Five-component complete cases"],
["Pipeline steps passed",21,"End-to-end run_analysis.ps1"],
["Automated tests passed",9,"unittest"],
["Integrated fact rows",10116,"Cardinality preserved"],
["Rows with pesticide-use KG evidence",196,"Sparse; missing is not zero"],
["Crosswalk T1 exact unique",21,"Publication-eligible rule match"],
["Crosswalk T2 provisional",22,"Requires review"],
["Crosswalk ambiguous individual",9,"Explicit review required"],
["Crosswalk unmatched individual",58,"Controlled review required"],
["Eurostat aggregate/composite blocked",106,"No forced single EPPO mapping"],
],columns=["metric","value","note"])
qa.to_csv(OUT/"qa_export.csv",index=False)

print("excel exports ready")
for p in sorted(OUT.glob("*_export.csv")):
    print(p.name, sum(1 for _ in open(p,encoding="utf-8"))-1)
