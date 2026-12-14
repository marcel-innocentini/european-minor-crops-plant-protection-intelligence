from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
PROFILE=ROOT/"data/processed/eumuda_official_grouped_crop_profile.csv"
FACT=ROOT/"data/processed/integrated_crop_country_year_2019_2024.csv"
OUT=ROOT/"data/processed"
META=ROOT/"data/metadata"

p=pd.read_csv(PROFILE,dtype=str,keep_default_na=False)
num_cols=["official_priority_points","member_countries_count","unique_pests","minor_share_reported"]
for c in num_cols:
    p[c]=pd.to_numeric(p[c],errors="coerce")

f=pd.read_csv(FACT,dtype=str,keep_default_na=False)
for c in ["year","area_ha","use_kg_topclasses_sum_partial","kg_active_substance_per_crop_ha_partial","use_topclass_available_count"]:
    f[c]=pd.to_numeric(f[c],errors="coerce")

# Annual area totals from reported country observations, then robust median across 2019-2024.
area_year=f[f["area_ha"].notna()].groupby(["eppo_crop_code","year"],as_index=False).agg(
    annual_reported_area_ha=("area_ha","sum"),
    reporting_countries=("eumuda_iso","nunique")
)
area_crop=area_year.groupby("eppo_crop_code",as_index=False).agg(
    median_annual_reported_area_ha=("annual_reported_area_ha","median"),
    mean_annual_reported_area_ha=("annual_reported_area_ha","mean"),
    min_annual_reported_area_ha=("annual_reported_area_ha","min"),
    max_annual_reported_area_ha=("annual_reported_area_ha","max"),
    area_years_available=("year","nunique"),
    median_reporting_countries=("reporting_countries","median")
)
latest=area_year.sort_values("year").groupby("eppo_crop_code").tail(1)[["eppo_crop_code","year","annual_reported_area_ha","reporting_countries"]]
latest=latest.rename(columns={"year":"latest_area_year","annual_reported_area_ha":"latest_reported_area_ha","reporting_countries":"latest_area_reporting_countries"})
area_crop=area_crop.merge(latest,on="eppo_crop_code",how="left")

# Pesticide-use evidence coverage; never impute missing use as zero.
obs_area=f[f["area_ha"].notna()].groupby("eppo_crop_code").size().reset_index(name="crop_country_years_with_area")
obs_use=f[f["use_topclass_available_count"].fillna(0)>0].groupby("eppo_crop_code").size().reset_index(name="crop_country_years_with_use_data")
use_summary=f[f["use_topclass_available_count"].fillna(0)>0].groupby("eppo_crop_code",as_index=False).agg(
    use_data_countries=("eumuda_iso","nunique"),
    use_data_years=("year","nunique"),
    median_partial_kg_per_ha=("kg_active_substance_per_crop_ha_partial","median"),
)
coverage=obs_area.merge(obs_use,on="eppo_crop_code",how="left")
coverage["crop_country_years_with_use_data"]=coverage["crop_country_years_with_use_data"].fillna(0)
coverage["pesticide_use_data_coverage_share"]=coverage["crop_country_years_with_use_data"]/coverage["crop_country_years_with_area"].replace(0,np.nan)
coverage=coverage.merge(use_summary,on="eppo_crop_code",how="left")

x=p.rename(columns={"code_crop":"eppo_crop_code"}).merge(area_crop,on="eppo_crop_code",how="inner").merge(coverage,on="eppo_crop_code",how="left")

# Percentile components. Higher = greater priority/economic exposure.
def pct_rank(s):
    return s.rank(method="average",pct=True)

x["c_priority"]=pct_rank(x["official_priority_points"])
x["c_geography"]=pct_rank(x["member_countries_count"])
x["c_pest_diversity"]=pct_rank(x["unique_pests"])
x["c_minor_prevalence"]=x["minor_share_reported"]
x["c_economic_scale"]=pct_rank(np.log1p(x["median_annual_reported_area_ha"]))

components=["c_priority","c_geography","c_pest_diversity","c_minor_prevalence","c_economic_scale"]
complete=x[components].notna().all(axis=1)
x["murpi_complete_case"]=complete

# Three predeclared scenarios. Scores are experimental, 0-100.
weights={
 "MURPI_equal5":{"c_priority":0.20,"c_geography":0.20,"c_pest_diversity":0.20,"c_minor_prevalence":0.20,"c_economic_scale":0.20},
 "MURPI_need_heavy":{"c_priority":0.40,"c_geography":0.20,"c_pest_diversity":0.15,"c_minor_prevalence":0.15,"c_economic_scale":0.10},
 "MURPI_scale_balanced":{"c_priority":0.30,"c_geography":0.20,"c_pest_diversity":0.15,"c_minor_prevalence":0.15,"c_economic_scale":0.20},
}
for name,w in weights.items():
    score=sum(x[k]*v for k,v in w.items())*100
    score=score.where(complete,np.nan)
    x[name]=score
    x[name+"_rank"]=score.rank(method="min",ascending=False)

# Rank stability.
score_cols=list(weights.keys())
corr=x.loc[complete,score_cols].corr(method="spearman")
corr.to_csv(META/"murpi_scenario_spearman.csv")
top_sets={c:set(x.loc[complete].nsmallest(20,c+"_rank")["eppo_crop_code"]) for c in score_cols}
stability=[]
for i,a in enumerate(score_cols):
    for b in score_cols[i+1:]:
        inter=len(top_sets[a]&top_sets[b])
        union=len(top_sets[a]|top_sets[b])
        stability.append({"scenario_a":a,"scenario_b":b,"top20_intersection":inter,"top20_jaccard":inter/union if union else np.nan})
pd.DataFrame(stability).to_csv(META/"murpi_top20_stability.csv",index=False)

x=x.sort_values(["MURPI_equal5","official_priority_points"],ascending=[False,False])
x.to_csv(OUT/"murpi_experimental_all_mapped_crops.csv",index=False)
x.loc[complete].head(50).to_csv(OUT/"murpi_experimental_ranked_complete_cases.csv",index=False)

method=pd.DataFrame([
 ["universe_mapped_crops",len(x)],
 ["complete_case_crops",int(complete.sum())],
 ["component_priority","Percentile of official EUMUDA grouped priority points"],
 ["component_geography","Percentile of EUMUDA member-country spread"],
 ["component_pest_diversity","Percentile of unique EUMUDA pest codes"],
 ["component_minor_prevalence","Share minor among reported EUMUDA crop-status records"],
 ["component_economic_scale","Percentile of log1p median annual reported Eurostat area, 2019-2024"],
 ["pesticide_use","Coverage/evidence only; excluded from score because reporting is sparse and non-random"],
],columns=["item","definition_or_value"])
method.to_csv(META/"murpi_method_summary.csv",index=False)

print(method.to_string(index=False))
print("\nSPEARMAN")
print(corr.to_string())
print("\nTOP20 STABILITY")
print(pd.DataFrame(stability).to_string(index=False))
print("\nTOP 20 EQUAL5")
cols=["eppo_crop_code","crop_name","MURPI_equal5","official_priority_points","member_countries_count","unique_pests","minor_share_reported","median_annual_reported_area_ha","pesticide_use_data_coverage_share"]
print(x.loc[complete,cols].head(20).to_string(index=False))
