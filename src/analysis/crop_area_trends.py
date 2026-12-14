from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
CW=ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv"
AREA=ROOT/"data/processed/eurostat/apro_cpsh1_long.csv.gz"

cw=pd.read_csv(CW,dtype=str,keep_default_na=False)
cw=cw[cw["mapping_tier"].isin(["T1_EXACT_UNIQUE","T2_SINGULAR_UNIQUE"])][
    ["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_tier"]
].rename(columns={"eppo_candidate_codes":"eppo_crop_code"})

d=pd.read_csv(AREA,dtype=str,compression="gzip",keep_default_na=False)
d=d[(d["crops"].isin(cw["eurostat_crop_code"]))&(d["strucpro"]=="AR_THS_HA")].copy()
d["year"]=pd.to_numeric(d["time_period"],errors="coerce")
d["area_ha"]=pd.to_numeric(d["value"],errors="coerce")*1000
d=d[(d["year"]>=2010)&(d["year"]<=2024)&d["area_ha"].notna()]
d=d.merge(cw,left_on="crops",right_on="eurostat_crop_code",how="left")

years=range(2010,2025)
required_years=12  # >=80% of 15-year window

def log_trend(year, value):
    z=pd.DataFrame({"year":year,"value":value}).dropna()
    z=z[z["value"]>0]
    if len(z)<8:
        return np.nan,np.nan,np.nan,len(z)
    x=z["year"].values.astype(float)
    y=np.log(z["value"].values.astype(float))
    slope,intercept=np.polyfit(x,y,1)
    pred=intercept+slope*x
    ss_res=((y-pred)**2).sum()
    ss_tot=((y-y.mean())**2).sum()
    r2=1-ss_res/ss_tot if ss_tot>0 else np.nan
    annual_pct=(np.exp(slope)-1)*100
    return slope,annual_pct,r2,len(z)

rows=[]
annual_out=[]
for code,sub in d.groupby("eppo_crop_code"):
    counts=sub.groupby("geo")["year"].nunique()
    stable=set(counts[counts>=required_years].index)
    balanced=sub[sub["geo"].isin(stable)]
    ann=balanced.groupby("year",as_index=False).agg(
        balanced_area_ha=("area_ha","sum"),
        stable_reporting_countries=("geo","nunique")
    )
    slope,pct,r2,nobs=log_trend(ann["year"],ann["balanced_area_ha"])
    meta=sub.iloc[0]
    rows.append({
        "eppo_crop_code":code,
        "eurostat_crop_code":meta["eurostat_crop_code"],
        "eurostat_crop_label":meta["eurostat_crop_label"],
        "mapping_tier":meta["mapping_tier"],
        "stable_countries":len(stable),
        "trend_year_observations":nobs,
        "log_area_slope":slope,
        "annual_area_change_pct":pct,
        "trend_r2":r2,
        "trend_class":("insufficient" if pd.isna(pct) else "increasing" if pct>1 else "decreasing" if pct<-1 else "approximately_stable"),
        "balanced_area_first_ha":ann.sort_values("year")["balanced_area_ha"].iloc[0] if len(ann) else np.nan,
        "balanced_area_last_ha":ann.sort_values("year")["balanced_area_ha"].iloc[-1] if len(ann) else np.nan,
    })
    if len(ann):
        ann=ann.assign(eppo_crop_code=code)
        annual_out.append(ann)

res=pd.DataFrame(rows).sort_values("annual_area_change_pct",ascending=False)
annual=pd.concat(annual_out,ignore_index=True) if annual_out else pd.DataFrame()
res.to_csv(ROOT/"data/processed/crop_area_trends_2010_2024_balanced_panel.csv",index=False)
annual.to_csv(ROOT/"data/processed/crop_area_balanced_panel_annual.csv",index=False)

print("crops",len(res),"with trend",int(res["annual_area_change_pct"].notna().sum()))
print("\nFASTEST INCREASE")
print(res[["eppo_crop_code","eurostat_crop_label","stable_countries","annual_area_change_pct","trend_r2","trend_class"]].head(12).to_string(index=False))
print("\nFASTEST DECLINE")
print(res[["eppo_crop_code","eurostat_crop_label","stable_countries","annual_area_change_pct","trend_r2","trend_class"]].tail(12).sort_values("annual_area_change_pct").to_string(index=False))
