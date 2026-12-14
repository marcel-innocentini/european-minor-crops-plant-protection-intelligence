from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
cw=pd.read_csv(ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv",dtype=str,keep_default_na=False)
use=cw[cw["mapping_tier"].isin(["T1_EXACT_UNIQUE","T2_SINGULAR_UNIQUE"])].copy()
use=use[["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_tier"]]

f=ROOT/"data/processed/eurostat/apro_cpsh1_long.csv.gz"
chunks=[]
for ch in pd.read_csv(f,dtype=str,chunksize=250000,compression="gzip",keep_default_na=False):
    x=ch[ch["crops"].isin(use["eurostat_crop_code"]) & ch["strucpro"].isin(["AR_THS_HA","MAR_THS_HA","HPRD_HUMD_EU_THS_T","YLD_HUMD_EU_T_HA"])].copy()
    if len(x): chunks.append(x)
d=pd.concat(chunks,ignore_index=True) if chunks else pd.DataFrame()
d["value_num"]=pd.to_numeric(d["value"],errors="coerce")
d["year"]=pd.to_numeric(d["time_period"],errors="coerce")

rows=[]
for code,sub in d.groupby("crops"):
    row={"eurostat_crop_code":code}
    for metric in ["AR_THS_HA","MAR_THS_HA","HPRD_HUMD_EU_THS_T","YLD_HUMD_EU_T_HA"]:
        s=sub[(sub["strucpro"]==metric)&sub["value_num"].notna()]
        row[metric+"_obs"]=len(s)
        row[metric+"_countries"]=s["geo"].nunique()
        row[metric+"_latest_year"]=s["year"].max() if len(s) else np.nan
    rows.append(row)
a=pd.DataFrame(rows).merge(use,on="eurostat_crop_code",how="right")
a.to_csv(ROOT/"data/metadata/mapped_crop_area_measure_coverage.csv",index=False)

print("mapped crops",len(use))
print("AR present",int((pd.to_numeric(a["AR_THS_HA_obs"],errors="coerce").fillna(0)>0).sum()))
print("MAR present",int((pd.to_numeric(a["MAR_THS_HA_obs"],errors="coerce").fillna(0)>0).sum()))
print("both",int(((pd.to_numeric(a["AR_THS_HA_obs"],errors="coerce").fillna(0)>0)&(pd.to_numeric(a["MAR_THS_HA_obs"],errors="coerce").fillna(0)>0)).sum()))
print("neither",int(((pd.to_numeric(a["AR_THS_HA_obs"],errors="coerce").fillna(0)==0)&(pd.to_numeric(a["MAR_THS_HA_obs"],errors="coerce").fillna(0)==0)).sum()))
print(a[["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes","mapping_tier","AR_THS_HA_obs","MAR_THS_HA_obs","AR_THS_HA_latest_year","MAR_THS_HA_latest_year"]].to_string(index=False))
