from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
CW=ROOT/"data/processed/eurostat_eppo_crosswalk_v2.csv"
AREA=ROOT/"data/processed/eurostat/apro_cpsh1_long.csv.gz"
USE=ROOT/"data/processed/eurostat/aei_pestuse_long.csv.gz"
STATUS=ROOT/"data/processed/eumuda_minor_major_collapsed.csv"

cw=pd.read_csv(CW,dtype=str,keep_default_na=False)
cw=cw[cw["validated_eppo_code"].str.strip()!=""].copy()
cw=cw[["eurostat_crop_code","eurostat_crop_label","validated_eppo_code","mapping_status_v2"]]
cw=cw.rename(columns={"validated_eppo_code":"eppo_crop_code","mapping_status_v2":"mapping_tier"})

geo_map={"EL":"GR","UK":"GB"}

area=pd.read_csv(AREA,dtype=str,compression="gzip",keep_default_na=False)
area=area[(area["crops"].isin(cw["eurostat_crop_code"])) & (area["strucpro"]=="AR_THS_HA")].copy()
area["year"]=pd.to_numeric(area["time_period"],errors="coerce")
area=area[(area["year"]>=2019)&(area["year"]<=2024)]
area["area_thousand_ha"]=pd.to_numeric(area["value"],errors="coerce")
area["area_ha"]=area["area_thousand_ha"]*1000.0
area["eumuda_iso"]=area["geo"].replace(geo_map)
area=area.merge(cw,left_on="crops",right_on="eurostat_crop_code",how="left",validate="many_to_one")
area_fact=area[[
 "eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier",
 "eumuda_iso","geo","year","area_ha","area_thousand_ha","source_status","source_cell"
]].copy()

top=["F","H","I","M","PGR","ZR"]
use=pd.read_csv(USE,dtype=str,compression="gzip",keep_default_na=False)
use=use[(use["crops"].isin(cw["eurostat_crop_code"])) & (use["pesticid"].isin(top))].copy()
use["year"]=pd.to_numeric(use["time_period"],errors="coerce")
use=use[(use["year"]>=2019)&(use["year"]<=2024)]
use["use_value"]=pd.to_numeric(use["value"],errors="coerce")
use["eumuda_iso"]=use["geo"].replace(geo_map)
use=use.merge(cw,left_on="crops",right_on="eurostat_crop_code",how="left",validate="many_to_one")
use_fact=use[[
 "eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier",
 "eumuda_iso","geo","year","pesticid","unit","use_value","source_status","source_cell"
]].copy()

idx=["eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier","eumuda_iso","year"]
kg=use_fact[use_fact["unit"]=="KG"].pivot_table(index=idx,columns="pesticid",values="use_value",aggfunc="first").reset_index()
kg.columns=[str(c) for c in kg.columns]
for c in top:
    if c not in kg.columns: kg[c]=np.nan
    kg.rename(columns={c:f"use_kg_{c}"},inplace=True)
kgcols=[f"use_kg_{c}" for c in top]
kg["use_topclass_available_count"]=kg[kgcols].notna().sum(axis=1)
kg["use_kg_topclasses_sum_partial"]=kg[kgcols].sum(axis=1,min_count=1)

fact=area_fact.merge(kg,on=idx,how="left",validate="one_to_one")
status=pd.read_csv(STATUS,dtype=str,keep_default_na=False)
fact=fact.merge(status,on=["eppo_crop_code","eumuda_iso"],how="left",validate="many_to_one")
fact["kg_active_substance_per_crop_ha_partial"]=pd.to_numeric(fact["use_kg_topclasses_sum_partial"],errors="coerce")/pd.to_numeric(fact["area_ha"],errors="coerce")
fact.loc[pd.to_numeric(fact["area_ha"],errors="coerce")<=0,"kg_active_substance_per_crop_ha_partial"]=np.nan

area_fact.to_csv(ROOT/"data/processed/crop_country_area_validated_v2_2019_2024.csv",index=False)
use_fact.to_csv(ROOT/"data/processed/crop_country_pesticide_use_validated_v2_2019_2024.csv",index=False)
fact.to_csv(ROOT/"data/processed/integrated_crop_country_year_validated_v2_2019_2024.csv",index=False)

old=pd.read_csv(ROOT/"data/metadata/integrated_fact_coverage.csv")
oldmap={r.metric:r.value for r in old.itertuples()}
audit=pd.DataFrame([
 ["validated_eurostat_crops",cw["eurostat_crop_code"].nunique()],
 ["validated_eppo_codes",cw["eppo_crop_code"].nunique()],
 ["area_rows",len(area_fact)],
 ["area_observed",int(area_fact["area_ha"].notna().sum())],
 ["pesticide_use_topclass_rows",len(use_fact)],
 ["integrated_rows",len(fact)],
 ["rows_with_any_topclass_kg",int(fact["use_topclass_available_count"].fillna(0).astype(float).gt(0).sum())],
 ["rows_with_eumuda_crop_status",int(fact["crop_status_collapsed"].fillna("").ne("").sum())],
],columns=["metric","strict_v2_value"])
audit["old_43_mapping_value"]=audit["metric"].map(oldmap)
audit["delta_vs_old"]=audit["strict_v2_value"]-audit["old_43_mapping_value"]
audit.to_csv(ROOT/"data/metadata/integrated_fact_validated_v2_coverage.csv",index=False)

excluded=pd.read_csv(CW,dtype=str,keep_default_na=False)
excluded=excluded[(excluded["mapping_tier"]=="T2_SINGULAR_UNIQUE") & (excluded["validated_eppo_code"].str.strip()=="")]
excluded[["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_status_v2","validation_evidence_class","validation_evidence_url"]].to_csv(
 ROOT/"data/metadata/strict_v2_excluded_t2_mappings.csv",index=False
)

print("STRICT V2 VALIDATED MAPPINGS",len(cw))
print(audit.to_string(index=False))
print("\nEXCLUDED T2")
print(excluded[["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_status_v2"]].to_string(index=False))
