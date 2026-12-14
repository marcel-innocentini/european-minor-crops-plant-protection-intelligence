from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
score={"1":4,"x":1,"0":0,"":0}
d["points"]=d["priority"].map(score).fillna(0).astype(float)
d["status_clean"]=d["status_description"].str.strip()
d["is_resolved"]=d["status_clean"].str.lower().str.contains("resolved",na=False)
d["has_status"]=d["status_clean"]!=""
g["prioritytotal_num"]=pd.to_numeric(g["prioritytotal"],errors="coerce").fillna(0)

summary=pd.DataFrame([
 {"subset":"all_detailed","records":len(d),"points":d["points"].sum()},
 {"subset":"status_blank","records":int((~d["has_status"]).sum()),"points":d.loc[~d["has_status"],"points"].sum()},
 {"subset":"status_populated","records":int(d["has_status"].sum()),"points":d.loc[d["has_status"],"points"].sum()},
 {"subset":"resolved_status","records":int(d["is_resolved"].sum()),"points":d.loc[d["is_resolved"],"points"].sum()},
 {"subset":"nonresolved_or_blank","records":int((~d["is_resolved"]).sum()),"points":d.loc[~d["is_resolved"],"points"].sum()},
 {"subset":"grouped_published","records":len(g),"points":g["prioritytotal_num"].sum()},
])
print(summary.to_string(index=False))
summary.to_csv(ROOT/"data/metadata/eumuda_priority_reconciliation_subsets.csv",index=False)

print("\nSTATUS x PRIORITY")
print(pd.crosstab(d["status_clean"].replace("","<blank>"),d["priority"],margins=True).to_string())

# Does every individual crop-pest appear in grouped?
ind_pairs=d[["code_crop","code_pest"]].drop_duplicates()
grp_pairs=g[["code_crop","code_pest"]].drop_duplicates()
cmp=ind_pairs.merge(grp_pairs,on=["code_crop","code_pest"],how="left",indicator=True)
print("\nIndividual unique crop-pest pairs",len(ind_pairs))
print("Grouped unique crop-pest pairs",len(grp_pairs))
print(cmp["_merge"].value_counts().to_string())

missing_pairs=cmp[cmp["_merge"]=="left_only"][["code_crop","code_pest"]]
missing_records=d.merge(missing_pairs,on=["code_crop","code_pest"],how="inner")
print("\nRecords in pairs absent from grouped:",len(missing_records),"points",missing_records["points"].sum())
print(pd.crosstab(missing_records["status_clean"].replace("","<blank>"),missing_records["priority"],margins=True).to_string())

missing_records.to_csv(ROOT/"data/metadata/eumuda_records_in_pairs_absent_from_grouped.csv",index=False)
