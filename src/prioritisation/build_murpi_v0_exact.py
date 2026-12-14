from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
CW=ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv"
EU=ROOT/"data/processed/eurostat/apro_cpsh1_long.csv.gz"
EG=ROOT/"data/interim/eumuda_grouped_public.csv"
MM=ROOT/"data/interim/eumuda_minor_major_crops.csv"
OUT=ROOT/"data/processed"
META=ROOT/"data/metadata"

cw=pd.read_csv(CW,dtype=str,keep_default_na=False)
cw=cw[cw["mapping_tier"]=="T1_EXACT_UNIQUE"].copy()
cw["eppo_code"]=cw["eppo_candidate_codes"]

eu=pd.read_csv(EU,dtype={"crops":str,"strucpro":str,"geo":str,"time_period":str})
eu=eu[(eu["time_period"]=="2024") & (~eu["is_missing"].astype(bool))].copy()
area=eu[eu["strucpro"].isin(["AR_THS_HA","MAR_THS_HA"])][["crops","geo","strucpro","value","source_status"]].copy()
area["value"]=pd.to_numeric(area["value"],errors="coerce")
area["measure_rank"]=area["strucpro"].map({"AR_THS_HA":1,"MAR_THS_HA":2})
area=area.sort_values(["crops","geo","measure_rank"]).drop_duplicates(["crops","geo"],keep="first")
area=area.rename(columns={"value":"area_thousand_ha","strucpro":"area_measure","source_status":"area_status"})

x=cw[["eurostat_crop_code","eurostat_crop_label","eppo_code"]].merge(
    area,left_on="eurostat_crop_code",right_on="crops",how="left"
)

g=pd.read_csv(EG,dtype=str,keep_default_na=False,encoding="utf-8-sig")
g["prioritytotal_num"]=pd.to_numeric(g["prioritytotal"],errors="coerce").fillna(0)
g["frequency_num"]=pd.to_numeric(g["nbroccurence"],errors="coerce").fillna(0)
gp=g.groupby("code_crop",as_index=False).agg(
    official_priority_points=("prioritytotal_num","sum"),
    crop_pest_pairs=("code_pest","size"),
    need_occurrences=("frequency_num","sum"),
    unique_pests=("code_pest","nunique"),
)
x=x.merge(gp,left_on="eppo_code",right_on="code_crop",how="left")

m=pd.read_csv(MM,dtype=str,keep_default_na=False,encoding="utf-8-sig")
ms=m.groupby("crop_eppo_code",as_index=False).agg(
    status_records=("is_minor","size"),
    minor_records=("is_minor",lambda s:(s=="minor").sum()),
    major_records=("is_minor",lambda s:(s=="major").sum()),
    status_countries=("country_name","nunique"),
    latest_status_year=("last_update_year",lambda s:pd.to_numeric(s,errors="coerce").max())
)
ms["minor_share"]=ms["minor_records"]/(ms["minor_records"]+ms["major_records"]).replace(0,np.nan)
x=x.merge(ms,left_on="eppo_code",right_on="crop_eppo_code",how="left")

def sum_min1(s):
    return s.sum(min_count=1)

summary=x.groupby(["eurostat_crop_code","eurostat_crop_label","eppo_code"],as_index=False).agg(
    eurostat_countries_with_area=("area_thousand_ha",lambda s:int(s.notna().sum())),
    total_area_thousand_ha_2024=("area_thousand_ha",sum_min1),
    median_country_area_thousand_ha_2024=("area_thousand_ha","median"),
    official_priority_points=("official_priority_points","max"),
    crop_pest_pairs=("crop_pest_pairs","max"),
    need_occurrences=("need_occurrences","max"),
    unique_pests=("unique_pests","max"),
    status_records=("status_records","max"),
    minor_records=("minor_records","max"),
    major_records=("major_records","max"),
    status_countries=("status_countries","max"),
    minor_share=("minor_share","max"),
    latest_status_year=("latest_status_year","max")
)
summary["area_data_available"]=summary["total_area_thousand_ha_2024"].notna()

summary["need_component"]=np.log1p(summary["official_priority_points"].fillna(0))
summary["breadth_component"]=np.log1p(summary["need_occurrences"].fillna(0))
summary["minor_status_component"]=summary["minor_share"]

# Scarcity is only defined where area exists. Missing area remains missing; it is not interpreted as zero.
area_log=np.log1p(summary["total_area_thousand_ha_2024"])
amin=area_log.min(skipna=True); amax=area_log.max(skipna=True)
summary["scarcity_component"]=np.nan
if pd.notna(amin) and pd.notna(amax) and amax>amin:
    summary.loc[area_log.notna(),"scarcity_component"]=1-(area_log[area_log.notna()]-amin)/(amax-amin)

def minmax(s):
    s=s.astype(float)
    out=pd.Series(np.nan,index=s.index,dtype=float)
    ok=s.notna()
    if not ok.any():
        return out
    lo=s[ok].min(); hi=s[ok].max()
    if hi==lo:
        out.loc[ok]=0.5
    else:
        out.loc[ok]=(s[ok]-lo)/(hi-lo)
    return out

base=["need_component","breadth_component","minor_status_component","scarcity_component"]
for c in base:
    summary[c+"_norm"]=minmax(summary[c])

cols=[c+"_norm" for c in base]
# Require all four components for score comparability.
summary["murpi_v0_complete_case"]=summary[cols].notna().all(axis=1)
summary["murpi_v0_equal"]=np.nan
summary.loc[summary["murpi_v0_complete_case"],"murpi_v0_equal"]=summary.loc[summary["murpi_v0_complete_case"],cols].mean(axis=1)
summary["murpi_v0_rank"]=summary["murpi_v0_equal"].rank(method="min",ascending=False,na_option="bottom")

weight_sets={
    "equal":[0.25,0.25,0.25,0.25],
    "needs_heavy":[0.40,0.25,0.20,0.15],
    "minor_status_heavy":[0.25,0.20,0.40,0.15],
    "scarcity_heavy":[0.25,0.20,0.20,0.35],
    "breadth_heavy":[0.25,0.40,0.20,0.15],
}
sens=[]
for name,w in weight_sets.items():
    tmp=summary[["eurostat_crop_code","eurostat_crop_label","eppo_code","murpi_v0_complete_case"]].copy()
    tmp["scenario"]=name
    tmp["score"]=np.nan
    ok=summary["murpi_v0_complete_case"]
    tmp.loc[ok,"score"]=sum(summary.loc[ok,c]*wi for c,wi in zip(cols,w))
    tmp["rank"]=tmp["score"].rank(method="min",ascending=False,na_option="bottom")
    sens.append(tmp)
sens=pd.concat(sens,ignore_index=True)

summary=summary.sort_values(["murpi_v0_complete_case","murpi_v0_equal","official_priority_points"],ascending=[False,False,False])
summary.to_csv(OUT/"murpi_v0_exact_crosswalk.csv",index=False)
sens.to_csv(OUT/"murpi_v0_weight_sensitivity.csv",index=False)

stab=sens[sens["murpi_v0_complete_case"]].pivot(index=["eurostat_crop_code","eurostat_crop_label","eppo_code"],columns="scenario",values="rank").reset_index()
rankcols=[c for c in stab.columns if c not in ["eurostat_crop_code","eurostat_crop_label","eppo_code"]]
stab["rank_min"]=stab[rankcols].min(axis=1)
stab["rank_max"]=stab[rankcols].max(axis=1)
stab["rank_range"]=stab["rank_max"]-stab["rank_min"]
stab.to_csv(META/"murpi_v0_rank_stability.csv",index=False)

qa=pd.DataFrame({
 "metric":["exact_crosswalk_crops","with_area_2024","without_area_2024","complete_case_murpi","missing_area_not_zero"],
 "value":[len(summary),int(summary["area_data_available"].sum()),int((~summary["area_data_available"]).sum()),int(summary["murpi_v0_complete_case"].sum()),bool(summary.loc[~summary["area_data_available"],"total_area_thousand_ha_2024"].isna().all())]
})
qa.to_csv(META/"murpi_v0_qa.csv",index=False)

print(qa.to_string(index=False))
print("\nTOP COMPLETE-CASE MURPI V0")
print(summary.loc[summary["murpi_v0_complete_case"],["eurostat_crop_code","eurostat_crop_label","eppo_code","official_priority_points","minor_share","total_area_thousand_ha_2024","murpi_v0_equal","murpi_v0_rank"]].head(15).to_string(index=False))
print("\nCROPS EXCLUDED FOR MISSING AREA")
print(summary.loc[~summary["area_data_available"],["eurostat_crop_code","eurostat_crop_label","eppo_code","official_priority_points","minor_share"]].to_string(index=False))
if len(stab):
    print("\nRank stability median range",float(stab["rank_range"].median()),"max",float(stab["rank_range"].max()))
