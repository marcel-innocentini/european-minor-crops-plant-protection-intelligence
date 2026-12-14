from pathlib import Path
import pandas as pd
from collections import defaultdict, deque

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
g=pd.read_csv(ROOT/"data/interim/eumuda_grouped_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
g["prioritytotal"]=pd.to_numeric(g["prioritytotal"],errors="coerce").fillna(0.0)
g["frequency"]=pd.to_numeric(g["nbroccurence"],errors="coerce").fillna(0.0)

# Aggregate to unique crop-pest edge while retaining official totals.
edges=g.groupby(["code_crop","code_pest"],as_index=False).agg(
    crop_name=("crop",lambda s:next((x.strip() for x in s if str(x).strip()),"")),
    pest_scientific_name=("scientific_pest",lambda s:next((x.strip() for x in s if str(x).strip()),"")),
    pest_common_name=("pest",lambda s:next((x.strip() for x in s if str(x).strip()),"")),
    priority_points=("prioritytotal","sum"),
    frequency=("frequency","sum"),
    grouped_rows=("code_pest","size"),
)
edges["crop_node"]="crop:"+edges["code_crop"]
edges["pest_node"]="pest:"+edges["code_pest"]
edges.to_csv(ROOT/"data/processed/crop_pest_network_edges.csv",index=False)

crop_nodes=edges.groupby(["code_crop","crop_name"],as_index=False).agg(
    degree=("code_pest","nunique"),
    weighted_priority_degree=("priority_points","sum"),
    weighted_frequency_degree=("frequency","sum"),
    max_edge_priority=("priority_points","max"),
)
crop_nodes["node_id"]="crop:"+crop_nodes["code_crop"]
crop_nodes["node_type"]="crop"

pest_nodes=edges.groupby(["code_pest","pest_scientific_name","pest_common_name"],as_index=False).agg(
    degree=("code_crop","nunique"),
    weighted_priority_degree=("priority_points","sum"),
    weighted_frequency_degree=("frequency","sum"),
    max_edge_priority=("priority_points","max"),
)
pest_nodes["node_id"]="pest:"+pest_nodes["code_pest"]
pest_nodes["node_type"]="pest"

# Connected components on the bipartite graph.
adj=defaultdict(set)
for _,r in edges.iterrows():
    a="crop:"+r["code_crop"]; b="pest:"+r["code_pest"]
    adj[a].add(b); adj[b].add(a)
comp={}
cid=0
for node in adj:
    if node in comp: continue
    cid+=1
    q=deque([node]); comp[node]=cid
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in comp:
                comp[v]=cid; q.append(v)
crop_nodes["component_id"]=crop_nodes["node_id"].map(comp)
pest_nodes["component_id"]=pest_nodes["node_id"].map(comp)

nodes=pd.concat([
    crop_nodes.rename(columns={"code_crop":"code","crop_name":"label"}),
    pest_nodes.assign(label=pest_nodes["pest_scientific_name"]).rename(columns={"code_pest":"code"})
],ignore_index=True,sort=False)
nodes.to_csv(ROOT/"data/processed/crop_pest_network_nodes.csv",index=False)

summary=pd.DataFrame([
 ["edges",len(edges)],["crop_nodes",crop_nodes["code_crop"].nunique()],
 ["pest_nodes",pest_nodes["code_pest"].nunique()],["connected_components",len(set(comp.values()))],
 ["total_official_priority_points",edges["priority_points"].sum()]
],columns=["metric","value"])
summary.to_csv(ROOT/"data/metadata/crop_pest_network_summary.csv",index=False)

print(summary.to_string(index=False))
print("\nTOP CROP HUBS")
print(crop_nodes.sort_values(["weighted_priority_degree","degree"],ascending=False).head(15)[["code_crop","crop_name","degree","weighted_priority_degree"]].to_string(index=False))
print("\nTOP PEST HUBS")
print(pest_nodes.sort_values(["weighted_priority_degree","degree"],ascending=False).head(15)[["code_pest","pest_scientific_name","degree","weighted_priority_degree"]].to_string(index=False))
