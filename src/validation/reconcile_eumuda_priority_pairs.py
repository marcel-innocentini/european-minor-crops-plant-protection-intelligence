from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
score={"1":4,"x":1,"0":0,"":0}
d["points"]=d["priority"].map(score).fillna(0).astype(float)
g["prioritytotal_num"]=pd.to_numeric(g["prioritytotal"],errors="coerce").fillna(0)

dp=d.groupby(["code_crop","code_pest"],as_index=False).agg(
 detailed_records=("id_use_crop","size"),
 detailed_countries=("isocountry","nunique"),
 detailed_points=("points","sum"),
 unique_functions=("function_description","nunique"),
 unique_areas=("area_of_use","nunique"),
)
gp=g.groupby(["code_crop","code_pest"],as_index=False).agg(
 grouped_rows=("code_pest","size"),
 grouped_points=("prioritytotal_num","sum"),
 grouped_frequency=("nbroccurence",lambda s: pd.to_numeric(s,errors="coerce").sum()),
)
x=dp.merge(gp,on=["code_crop","code_pest"],how="outer")
x["difference"]=x["detailed_points"]-x["grouped_points"]
x["abs_difference"]=x["difference"].abs()
x["match"]=x["abs_difference"]<1e-9
x=x.sort_values(["abs_difference","detailed_points"],ascending=[False,False])
x.to_csv(ROOT/"data/metadata/eumuda_pair_priority_reconciliation.csv",index=False)

print("pairs",len(x),"matching",int(x["match"].sum()),"different",int((~x["match"]).sum()))
print("sum difference",x["difference"].sum())
print("\nTOP DIFFERENCES")
print(x.head(30).to_string(index=False))

# Country duplication inside a crop-pest pair.
k=["code_crop","code_pest","isocountry"]
dup=d.groupby(k,as_index=False).agg(
 records=("id_use_crop","size"),
 points=("points","sum"),
 functions=("function_description","nunique"),
 areas=("area_of_use","nunique"),
 priorities=("priority",lambda s:"|".join(sorted(set(s)))),
)
dup=dup[dup["records"]>1].sort_values(["records","points"],ascending=[False,False])
dup.to_csv(ROOT/"data/metadata/eumuda_duplicate_country_crop_pest.csv",index=False)
print("\ncountry-crop-pest combinations with >1 record",len(dup))
print(dup.head(30).to_string(index=False))

# Compare grouped frequency to number of countries, at pair level.
xf=x.copy()
xf["freq_minus_countries"]=xf["grouped_frequency"]-xf["detailed_countries"]
print("\nfrequency minus country count summary")
print(xf["freq_minus_countries"].describe().to_string())
print("nonzero",int((xf["freq_minus_countries"].fillna(0)!=0).sum()))
