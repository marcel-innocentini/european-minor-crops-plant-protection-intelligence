from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")

g["prioritytotal_num"]=pd.to_numeric(g["prioritytotal"],errors="coerce").fillna(0.0)
g["frequency_num"]=pd.to_numeric(g["nbroccurence"],errors="coerce").fillna(0.0)

def split_codes(series):
    out=set()
    for x in series:
        for part in str(x).split(","):
            part=part.strip()
            if part:
                out.add(part)
    return out

rows=[]
for code, sub in g.groupby("code_crop"):
    countries=split_codes(pd.concat([
        sub.get("central_isocountry",pd.Series(dtype=str)),
        sub.get("southern_isocountry",pd.Series(dtype=str)),
        sub.get("northern_isocountry",pd.Series(dtype=str)),
    ],ignore_index=True))
    zones=split_codes(sub.get("zones",pd.Series(dtype=str)))
    top=sub.sort_values(["prioritytotal_num","frequency_num"],ascending=[False,False]).iloc[0]
    rows.append({
        "code_crop":code,
        "crop_name":str(top.get("crop","")).strip(),
        "crop_qualifier":str(top.get("crop_qualifier","")).strip(),
        "crop_pest_pairs":int(len(sub)),
        "unique_pests":int(sub["code_pest"].replace("",np.nan).nunique()),
        "official_priority_points":float(sub["prioritytotal_num"].sum()),
        "sum_frequency":float(sub["frequency_num"].sum()),
        "max_pair_priority_points":float(sub["prioritytotal_num"].max()),
        "max_pair_frequency":float(sub["frequency_num"].max()),
        "member_countries_count":int(len(countries)),
        "member_countries":",".join(sorted(countries)),
        "zones_count":int(len(zones)),
        "zones":",".join(sorted(zones)),
        "functions_count":int(sub["function_description"].replace("",np.nan).nunique()),
        "top_pair_pest_code":str(top.get("code_pest","")).strip(),
        "top_pair_pest_name":str(top.get("scientific_pest","")).strip(),
        "top_pair_common_name":str(top.get("pest","")).strip(),
        "top_pair_points":float(top.get("prioritytotal_num",0)),
        "top_pair_frequency":float(top.get("frequency_num",0)),
    })
p=pd.DataFrame(rows)

mm=m.groupby("crop_eppo_code",as_index=False).agg(
    crop_status_records=("is_minor","size"),
    crop_status_countries=("country_name","nunique"),
    minor_country_records=("is_minor",lambda s:(s=="minor").sum()),
    major_country_records=("is_minor",lambda s:(s=="major").sum()),
    latest_crop_status_year=("last_update_year",lambda s:pd.to_numeric(s,errors="coerce").max())
).rename(columns={"crop_eppo_code":"code_crop"})
den=(mm["minor_country_records"]+mm["major_country_records"]).replace(0,np.nan)
mm["minor_share_reported"]=mm["minor_country_records"]/den

p=p.merge(mm,on="code_crop",how="left")
p["official_points_rank"]=p["official_priority_points"].rank(method="min",ascending=False).astype(int)
p["country_spread_rank"]=p["member_countries_count"].rank(method="min",ascending=False).astype(int)
p["pest_diversity_rank"]=p["unique_pests"].rank(method="min",ascending=False).astype(int)
p=p.sort_values(["official_priority_points","member_countries_count","unique_pests"],ascending=[False,False,False])

p.to_csv(ROOT/"data/processed/eumuda_official_grouped_crop_profile.csv",index=False)
p.head(50).to_csv(ROOT/"data/processed/eumuda_official_top50_crops.csv",index=False)

print("crops",len(p))
print("total official points",p["official_priority_points"].sum())
print(p[["official_points_rank","code_crop","crop_name","official_priority_points","member_countries_count","unique_pests","minor_share_reported","top_pair_pest_name","top_pair_points"]].head(20).to_string(index=False))
