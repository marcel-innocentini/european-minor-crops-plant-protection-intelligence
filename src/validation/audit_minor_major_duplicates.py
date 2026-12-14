from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
cn=pd.read_csv(ROOT/"data/processed/eumuda_country_crosswalk.csv",dtype=str,keep_default_na=False)
m=m.merge(cn,on="country_name",how="left")

grp=m.groupby(["crop_eppo_code","eumuda_iso"],as_index=False).agg(
 records=("is_minor","size"),
 unique_statuses=("is_minor",lambda s:len(set(x for x in s if x))),
 statuses=("is_minor",lambda s:"|".join(sorted(set(x for x in s if x)))),
 common_names=("common_name",lambda s:"|".join(sorted(set(x for x in s if x)))),
 qualifiers=("crop_qualifier_free_field",lambda s:"|".join(sorted(set(x for x in s if x)))),
 latest_update=("last_update_year",lambda s:max([int(x) for x in s if str(x).isdigit()] or [0]))
)
dup=grp[grp["records"]>1].sort_values(["unique_statuses","records"],ascending=[False,False])
conf=dup[dup["unique_statuses"]>1]
dup.to_csv(ROOT/"data/metadata/eumuda_minor_major_duplicate_crop_country.csv",index=False)
conf.to_csv(ROOT/"data/metadata/eumuda_minor_major_status_conflicts.csv",index=False)

print("crop-country keys",len(grp))
print("duplicate keys",len(dup))
print("conflicting status keys",len(conf))
print("\nCONFLICTS")
print(conf.to_string(index=False))
print("\nTOP DUPLICATES")
print(dup.head(30).to_string(index=False))
