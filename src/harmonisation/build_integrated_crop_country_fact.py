from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
CW=ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv"
AREA=ROOT/"data/processed/eurostat/apro_cpsh1_long.csv.gz"
USE=ROOT/"data/processed/eurostat/aei_pestuse_long.csv.gz"
MM=ROOT/"data/interim/eumuda_minor_major_crops.csv"
CNAME=ROOT/"data/processed/eumuda_country_crosswalk.csv"

cw=pd.read_csv(CW,dtype=str,keep_default_na=False)
cw=cw[cw["mapping_tier"].isin(["T1_EXACT_UNIQUE","T2_SINGULAR_UNIQUE"])].copy()
cw=cw[["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_tier"]]
cw=cw.rename(columns={"eppo_candidate_codes":"eppo_crop_code"})

geo_map={"EL":"GR","UK":"GB"}

# Area fact: AR_THS_HA = thousand hectares. Preserve flags and original source cell.
area=pd.read_csv(AREA,dtype=str,compression="gzip",keep_default_na=False)
area=area[(area["crops"].isin(cw["eurostat_crop_code"])) &
          (area["strucpro"]=="AR_THS_HA")].copy()
area["year"]=pd.to_numeric(area["time_period"],errors="coerce")
area=area[(area["year"]>=2019)&(area["year"]<=2024)]
area["area_thousand_ha"]=pd.to_numeric(area["value"],errors="coerce")
area["area_ha"]=area["area_thousand_ha"]*1000.0
area["eumuda_iso"]=area["geo"].replace(geo_map)
area=area.merge(cw,left_on="crops",right_on="eurostat_crop_code",how="left")
area_fact=area[[
    "eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier",
    "eumuda_iso","geo","year","area_ha","area_thousand_ha","source_status","source_cell"
]].copy()
area_fact.to_csv(ROOT/"data/processed/crop_country_area_2019_2024.csv",index=False)

# Pesticide-use fact: use top-level pesticide classes only to avoid summing hierarchy levels.
top_classes=["F","H","I","M","PGR","ZR"]
use=pd.read_csv(USE,dtype=str,compression="gzip",keep_default_na=False)
use=use[(use["crops"].isin(cw["eurostat_crop_code"])) &
        (use["pesticid"].isin(top_classes))].copy()
use["year"]=pd.to_numeric(use["time_period"],errors="coerce")
use=use[(use["year"]>=2019)&(use["year"]<=2024)]
use["use_value"]=pd.to_numeric(use["value"],errors="coerce")
use["eumuda_iso"]=use["geo"].replace(geo_map)
use=use.merge(cw,left_on="crops",right_on="eurostat_crop_code",how="left")
use_fact=use[[
    "eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier",
    "eumuda_iso","geo","year","pesticid","unit","use_value","source_status","source_cell"
]].copy()
use_fact.to_csv(ROOT/"data/processed/crop_country_pesticide_use_topclasses_2019_2024.csv",index=False)

# Wide top-class use measures by crop-country-year.
kg=use_fact[use_fact["unit"]=="KG"].pivot_table(
    index=["eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier","eumuda_iso","year"],
    columns="pesticid",values="use_value",aggfunc="first"
).reset_index()
kg.columns=[str(c) for c in kg.columns]
for c in top_classes:
    if c not in kg.columns: kg[c]=np.nan
    kg.rename(columns={c:f"use_kg_{c}"},inplace=True)
kg_cols=[f"use_kg_{c}" for c in top_classes]
# Sum only available top-level classes; retain count so partial totals are explicit.
kg["use_topclass_available_count"]=kg[kg_cols].notna().sum(axis=1)
kg["use_kg_topclasses_sum_partial"]=kg[kg_cols].sum(axis=1,min_count=1)

fact=area_fact.merge(kg,on=[
    "eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier","eumuda_iso","year"
],how="left")

# Add EUMUDA minor/major status.
mm=pd.read_csv(MM,dtype=str,keep_default_na=False,encoding="utf-8-sig")
cn=pd.read_csv(CNAME,dtype=str,keep_default_na=False)
mm=mm.merge(cn,on="country_name",how="left")
mm_small=mm[[
    "crop_eppo_code","eumuda_iso","is_minor","last_update_year","crop_source","crop_comments"
]].drop_duplicates()
mm_small=mm_small.rename(columns={"crop_eppo_code":"eppo_crop_code","is_minor":"eumuda_crop_status"})
fact=fact.merge(mm_small,on=["eppo_crop_code","eumuda_iso"],how="left")

# Intensity proxy: top-level kg divided by crop area. It is not application frequency.
fact["kg_active_substance_per_crop_ha_partial"] = (
    fact["use_kg_topclasses_sum_partial"] / fact["area_ha"]
)
fact.loc[fact["area_ha"]<=0,"kg_active_substance_per_crop_ha_partial"]=np.nan

fact.to_csv(ROOT/"data/processed/integrated_crop_country_year_2019_2024.csv",index=False)

# Coverage audit
audit=pd.DataFrame([
    ["mapped_eurostat_crops",cw["eurostat_crop_code"].nunique()],
    ["mapped_eppo_codes",cw["eppo_crop_code"].nunique()],
    ["area_rows",len(area_fact)],
    ["area_observed",int(area_fact["area_ha"].notna().sum())],
    ["pesticide_use_topclass_rows",len(use_fact)],
    ["integrated_rows",len(fact)],
    ["rows_with_any_topclass_kg",int(fact["use_topclass_available_count"].fillna(0).gt(0).sum())],
    ["rows_with_eumuda_crop_status",int(fact["eumuda_crop_status"].fillna("").ne("").sum())],
],columns=["metric","value"])
audit.to_csv(ROOT/"data/metadata/integrated_fact_coverage.csv",index=False)
print(audit.to_string(index=False))
print("\nstatus counts")
print(fact["eumuda_crop_status"].replace("","<missing>").fillna("<missing>").value_counts().to_string())
