from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
cn=pd.read_csv(ROOT/"data/processed/eumuda_country_crosswalk.csv",dtype=str,keep_default_na=False)
m=m.merge(cn,on="country_name",how="left")

rows=[]
for (code,iso),s in m.groupby(["crop_eppo_code","eumuda_iso"]):
    statuses=sorted(set(x for x in s["is_minor"] if x))
    if len(statuses)==1:
        collapsed=statuses[0]
        resolution="consistent"
    elif len(statuses)>1:
        collapsed="mixed_by_qualifier"
        resolution="conflict_requires_qualifier"
    else:
        collapsed=""
        resolution="missing"
    rows.append({
        "eppo_crop_code":code,
        "eumuda_iso":iso,
        "crop_status_collapsed":collapsed,
        "status_resolution":resolution,
        "source_records":len(s),
        "minor_records":int((s["is_minor"]=="minor").sum()),
        "major_records":int((s["is_minor"]=="major").sum()),
        "qualifier_count":int(s["crop_qualifier_free_field"].replace("",pd.NA).nunique()),
        "latest_update_year":max([int(x) for x in s["last_update_year"] if str(x).isdigit()] or [0]),
        "source_country_name":"|".join(sorted(set(x for x in s["country_name"] if x))),
    })
out=pd.DataFrame(rows)
out.to_csv(ROOT/"data/processed/eumuda_minor_major_collapsed.csv",index=False)
print(out["status_resolution"].value_counts().to_string())
print(out["crop_status_collapsed"].value_counts().to_string())
