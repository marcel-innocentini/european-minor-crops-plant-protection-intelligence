from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
path=ROOT/"data/processed/eurostat_eppo_crosswalk_v2.csv"
df=pd.read_csv(path,dtype=str,keep_default_na=False)

overrides={
    "V1000":{
        "reason":"Eurostat statistical grouping 'Brassicas' has explicit component categories V1100 Cauliflower and broccoli, V1200 Brussels sprouts, V1300 Cabbages and V1900 Other brassicas n.e.c.; do not assign one EPPO taxon.",
        "components":"V1100|V1200|V1300|V1900"
    },
    "T1000":{
        "reason":"Eurostat statistical grouping 'Oranges' has explicit component categories T1100 Navel oranges, T1200 White oranges, T1300 Blood oranges and T1900 Other oranges n.e.c.; do not assign one EPPO taxon.",
        "components":"T1100|T1200|T1300|T1900"
    }
}

rows=[]
for code,meta in overrides.items():
    mask=df["eurostat_crop_code"].eq(code)
    if mask.sum()!=1:
        raise RuntimeError(f"{code}: expected exactly one row, found {mask.sum()}")
    before=df.loc[mask,["eurostat_crop_code","eurostat_crop_label","mapping_tier","mapping_status_v2","eppo_candidate_codes"]].iloc[0].to_dict()
    df.loc[mask,"granularity"]="aggregate_or_composite"
    df.loc[mask,"mapping_tier"]="AGGREGATE_NO_DIRECT_EPPO"
    df.loc[mask,"mapping_status_v2"]="AGGREGATE_NO_DIRECT_EPPO_EXPLICIT"
    df.loc[mask,"validated_eppo_code"]=""
    df.loc[mask,"publication_eligible_without_review"]="False"
    df.loc[mask,"provisional_analysis_eligible"]="False"
    df.loc[mask,"validation_note"]=meta["reason"]
    df.loc[mask,"validation_evidence_class"]="eurostat_explicit_subcategory_grouping"
    df.loc[mask,"validation_evidence_url"]="https://ec.europa.eu/eurostat/databrowser/view/apro_cpsh1/default/table?lang=en"
    rows.append({
        **before,
        "new_mapping_tier":"AGGREGATE_NO_DIRECT_EPPO",
        "new_mapping_status_v2":"AGGREGATE_NO_DIRECT_EPPO_EXPLICIT",
        "component_codes":meta["components"],
        "reason":meta["reason"]
    })

df.to_csv(path,index=False)
pd.DataFrame(rows).to_csv(ROOT/"data/metadata/eurostat_grouping_overrides_v2.csv",index=False)

print(df["mapping_status_v2"].value_counts().to_string())
print("\nT2 review remaining")
print(df[df["mapping_status_v2"]=="T2_PUBLIC_EVIDENCE_REVIEW"][["eurostat_crop_code","eurostat_crop_label","eppo_candidate_codes"]].to_string(index=False))
