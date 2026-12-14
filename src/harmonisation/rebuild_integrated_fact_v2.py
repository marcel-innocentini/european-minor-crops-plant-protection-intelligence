from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
area=pd.read_csv(ROOT/"data/processed/crop_country_area_2019_2024.csv",dtype=str,keep_default_na=False)
use=pd.read_csv(ROOT/"data/processed/crop_country_pesticide_use_topclasses_2019_2024.csv",dtype=str,keep_default_na=False)
status=pd.read_csv(ROOT/"data/processed/eumuda_minor_major_collapsed.csv",dtype=str,keep_default_na=False)

area["area_ha"]=pd.to_numeric(area["area_ha"],errors="coerce")
area["year"]=pd.to_numeric(area["year"],errors="coerce")
use["use_value"]=pd.to_numeric(use["use_value"],errors="coerce")
use["year"]=pd.to_numeric(use["year"],errors="coerce")

top=["F","H","I","M","PGR","ZR"]
idx=["eppo_crop_code","eurostat_crop_code","eurostat_crop_label","mapping_tier","eumuda_iso","year"]
kg=use[use["unit"]=="KG"].pivot_table(index=idx,columns="pesticid",values="use_value",aggfunc="first").reset_index()
kg.columns=[str(c) for c in kg.columns]
for c in top:
    if c not in kg.columns: kg[c]=np.nan
    kg.rename(columns={c:f"use_kg_{c}"},inplace=True)
kgcols=[f"use_kg_{c}" for c in top]
kg["use_topclass_available_count"]=kg[kgcols].notna().sum(axis=1)
kg["use_kg_topclasses_sum_partial"]=kg[kgcols].sum(axis=1,min_count=1)

fact=area.merge(kg,on=idx,how="left",validate="one_to_one")
fact=fact.merge(status,on=["eppo_crop_code","eumuda_iso"],how="left",validate="many_to_one")
fact["kg_active_substance_per_crop_ha_partial"]=fact["use_kg_topclasses_sum_partial"]/fact["area_ha"]
fact.loc[fact["area_ha"]<=0,"kg_active_substance_per_crop_ha_partial"]=np.nan

out=ROOT/"data/processed/integrated_crop_country_year_2019_2024.csv"
fact.to_csv(out,index=False)

audit=pd.DataFrame([
 ["area_rows_input",len(area)],
 ["integrated_rows_output",len(fact)],
 ["cardinality_preserved",int(len(area)==len(fact))],
 ["area_observed",int(fact["area_ha"].notna().sum())],
 ["rows_with_any_topclass_kg",int(fact["use_topclass_available_count"].fillna(0).gt(0).sum())],
 ["status_minor",int((fact["crop_status_collapsed"]=="minor").sum())],
 ["status_major",int((fact["crop_status_collapsed"]=="major").sum())],
 ["status_mixed_by_qualifier",int((fact["crop_status_collapsed"]=="mixed_by_qualifier").sum())],
 ["status_missing",int((fact["crop_status_collapsed"].fillna("")=="").sum())],
],columns=["metric","value"])
audit.to_csv(ROOT/"data/metadata/integrated_fact_v2_coverage.csv",index=False)
print(audit.to_string(index=False))
