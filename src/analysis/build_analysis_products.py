from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
DETAIL=ROOT/"data/interim/eumuda_detailed_public.csv"
GROUP=ROOT/"data/interim/eumuda_grouped_public.csv"
MM=ROOT/"data/interim/eumuda_minor_major_crops.csv"
OUT=ROOT/"data/processed"
TAB=ROOT/"tableau"
META=ROOT/"data/metadata"
TAB.mkdir(parents=True,exist_ok=True)

d=pd.read_csv(DETAIL,dtype=str,keep_default_na=False,encoding="utf-8-sig")
g=pd.read_csv(GROUP,dtype=str,keep_default_na=False,encoding="utf-8-sig")
m=pd.read_csv(MM,dtype=str,keep_default_na=False,encoding="utf-8-sig")

score={"1":4,"x":1,"0":0,"":0}
d["official_priority_points"]=d["priority"].map(score).fillna(0).astype(int)
d["year_need_num"]=pd.to_numeric(d["year_need"],errors="coerce")
d["is_resolved"]=d["status_description"].str.lower().str.contains("resolved",na=False)

country=d.groupby(["isocountry","country_name"],as_index=False).agg(
    needs=("id_use_crop","nunique"),
    crops=("code_crop","nunique"),
    pests=("code_pest","nunique"),
    crop_pest_pairs=("id_use_crop",lambda s: d.loc[s.index,["code_crop","code_pest"]].drop_duplicates().shape[0]),
    top50_needs=("priority",lambda s:(s=="1").sum()),
    lower_priority_needs=("priority",lambda s:(s=="x").sum()),
    removal_needs=("priority",lambda s:(s=="0").sum()),
    official_points_recalc=("official_priority_points","sum"),
    resolved_needs=("is_resolved","sum"),
    first_need_year=("year_need_num","min"),
    last_need_year=("year_need_num","max")
)
country["top50_share"]=country["top50_needs"]/country["needs"].replace(0,np.nan)
country["resolved_share"]=country["resolved_needs"]/country["needs"].replace(0,np.nan)
country=country.sort_values(["official_points_recalc","needs"],ascending=False)
country.to_csv(OUT/"eumuda_country_profile.csv",index=False)

g["prioritytotal_num"]=pd.to_numeric(g["prioritytotal"],errors="coerce")
g["frequency_num"]=pd.to_numeric(g["nbroccurence"],errors="coerce")
edge_cols=["code_crop","crop","crop_qualifier","code_pest","scientific_pest","pest","frequency_num","prioritytotal_num","zones","function_description","ceg_name","crop_group_description","sub_crop_group_description"]
edges=g[[c for c in edge_cols if c in g.columns]].copy()
edges=edges.rename(columns={"frequency_num":"frequency","prioritytotal_num":"official_priority_points"})
edges["edge_key"]=edges["code_crop"]+"__"+edges["code_pest"]
edges.to_csv(OUT/"crop_pest_network_edges.csv",index=False)

crop_nodes=g.groupby("code_crop",as_index=False).agg(
    crop_name=("crop",lambda s:next((x for x in s if x),"")),
    pest_degree=("code_pest","nunique"),
    grouped_rows=("code_pest","size"),
    official_priority_points=("prioritytotal_num","sum"),
    need_occurrences=("frequency_num","sum"),
)
crop_nodes["node_type"]="crop"
crop_nodes.to_csv(OUT/"crop_network_nodes.csv",index=False)

pest_nodes=g.groupby("code_pest",as_index=False).agg(
    scientific_name=("scientific_pest",lambda s:next((x for x in s if x),"")),
    common_name=("pest",lambda s:next((x for x in s if x),"")),
    crop_degree=("code_crop","nunique"),
    grouped_rows=("code_crop","size"),
    official_priority_points=("prioritytotal_num","sum"),
    need_occurrences=("frequency_num","sum"),
)
pest_nodes["node_type"]="pest"
pest_nodes.to_csv(OUT/"pest_network_nodes.csv",index=False)

# Minor/major status by country for dashboard.
status=m.groupby(["country_name","crop_eppo_code","prefname","common_name"],as_index=False).agg(
    status=("is_minor",lambda s:"|".join(sorted(set(x for x in s if x)))),
    latest_update_year=("last_update_year",lambda s:pd.to_numeric(s,errors="coerce").max()),
    records=("is_minor","size")
)
status.to_csv(OUT/"minor_major_crop_status_by_country.csv",index=False)

# Tableau-ready files: clean field names and no Python indices.
country.to_csv(TAB/"country_profile.csv",index=False)
edges.to_csv(TAB/"crop_pest_edges.csv",index=False)
crop_nodes.to_csv(TAB/"crop_nodes.csv",index=False)
pest_nodes.to_csv(TAB/"pest_nodes.csv",index=False)
status.to_csv(TAB/"minor_major_status.csv",index=False)

# QA overview.
qa=[]
def add(source,metric,value):
    qa.append({"source":source,"metric":metric,"value":value})
add("EUMUDA detailed","records",len(d))
add("EUMUDA detailed","countries",d["isocountry"].replace("",np.nan).nunique())
add("EUMUDA detailed","crops",d["code_crop"].replace("",np.nan).nunique())
add("EUMUDA detailed","pests",d["code_pest"].replace("",np.nan).nunique())
add("EUMUDA detailed","missing_priority",(d["priority"]=="").sum())
add("EUMUDA detailed","resolved_status",d["is_resolved"].sum())
add("EUMUDA grouped","records",len(g))
add("EUMUDA grouped","unique_crop_pest_pairs",g[["code_crop","code_pest"]].drop_duplicates().shape[0])
add("EUMUDA grouped","total_priority_points",g["prioritytotal_num"].sum())
add("EUMUDA minor-major","records",len(m))
add("EUMUDA minor-major","minor_records",(m["is_minor"]=="minor").sum())
add("EUMUDA minor-major","major_records",(m["is_minor"]=="major").sum())
qa=pd.DataFrame(qa)
qa.to_csv(META/"analysis_product_qa.csv",index=False)

print("country profiles",len(country))
print("network edges",len(edges),"unique edge keys",edges["edge_key"].nunique())
print("crop nodes",len(crop_nodes),"pest nodes",len(pest_nodes))
print("\nTOP COUNTRIES BY RECALCULATED INDIVIDUAL POINTS")
print(country.head(12).to_string(index=False))
print("\nTOP PESTS BY CROP DEGREE")
print(pest_nodes.sort_values(["crop_degree","official_priority_points"],ascending=False).head(12).to_string(index=False))
