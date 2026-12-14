from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
path=ROOT/"data/processed/eurostat_eppo_crosswalk_v2.csv"
df=pd.read_csv(path,dtype=str,keep_default_na=False)

overrides={
    "F2200":{
        "label":"Kiwis",
        "evidence":"EUMUDA crop-status records contain multiple Actinidia concepts relevant to the broad kiwi label: ATIDE (Actinidia deliciosa), ATICH (A. chinensis) and ATIAR (A. arguta/baby kiwi).",
        "candidate_codes":"ATIDE|ATICH|ATIAR"
    },
    "F3300":{
        "label":"Blueberries",
        "evidence":"EUMUDA crop-status records contain multiple Vaccinium concepts relevant to the broad blueberry label, including VACCO (high-bush blueberry) and VACAN (lowbush blueberry), alongside additional Vaccinium taxa.",
        "candidate_codes":"VACCO|VACAN|VACVG|VACSS"
    }
}

audit=[]
for code,meta in overrides.items():
    mask=df["eurostat_crop_code"].eq(code)
    if mask.sum()!=1:
        raise RuntimeError(f"{code}: expected 1 row, found {mask.sum()}")
    before=df.loc[mask,["eurostat_crop_code","eurostat_crop_label","mapping_tier","mapping_status_v2","eppo_candidate_codes"]].iloc[0].to_dict()
    df.loc[mask,"granularity"]="broad_taxonomic_label"
    df.loc[mask,"mapping_tier"]="BROAD_ONE_TO_MANY"
    df.loc[mask,"mapping_status_v2"]="BROAD_ONE_TO_MANY_EXPLICIT"
    df.loc[mask,"validated_eppo_code"]=""
    df.loc[mask,"publication_eligible_without_review"]="False"
    df.loc[mask,"provisional_analysis_eligible"]="False"
    df.loc[mask,"validation_note"]=meta["evidence"]
    df.loc[mask,"validation_evidence_class"]="eumuda_multiple_taxa_for_broad_label"
    df.loc[mask,"validation_evidence_url"]="https://www.minoruses.eu/eumuda/minor_major_crops"
    audit.append({
        **before,
        "new_mapping_tier":"BROAD_ONE_TO_MANY",
        "new_mapping_status_v2":"BROAD_ONE_TO_MANY_EXPLICIT",
        "candidate_taxa":meta["candidate_codes"],
        "evidence":meta["evidence"]
    })

df.to_csv(path,index=False)
pd.DataFrame(audit).to_csv(ROOT/"data/metadata/eurostat_broad_label_overrides_v2.csv",index=False)

print(df["mapping_status_v2"].value_counts().to_string())
print("\nRemaining T2 review")
print(df[df["mapping_status_v2"]=="T2_PUBLIC_EVIDENCE_REVIEW"][["eurostat_crop_code","eurostat_crop_label"]].to_string(index=False))
