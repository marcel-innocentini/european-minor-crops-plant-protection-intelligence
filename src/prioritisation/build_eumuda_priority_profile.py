from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
DETAIL = ROOT / "data" / "interim" / "eumuda_detailed_public.csv"
GROUP = ROOT / "data" / "interim" / "eumuda_grouped_public.csv"
MINOR = ROOT / "data" / "interim" / "eumuda_minor_major_crops.csv"
OUT = ROOT / "data" / "processed"
META = ROOT / "data" / "metadata"

d = pd.read_csv(DETAIL, dtype=str, keep_default_na=False, encoding="utf-8-sig")
g = pd.read_csv(GROUP, dtype=str, keep_default_na=False, encoding="utf-8-sig")
m = pd.read_csv(MINOR, dtype=str, keep_default_na=False, encoding="utf-8-sig")

# Official MUCF scoring documented in the public grouped-table explanation.
score_map = {"1":4, "x":1, "0":0, "":np.nan}
d["official_priority_points"] = d["priority"].map(score_map)

# Crop-level detailed profile.
crop = d.groupby("code_crop", dropna=False).agg(
    crop_name=("crop", lambda s: next((x.strip() for x in s if str(x).strip()), "")),
    needs=("id_use_crop","nunique"),
    countries_with_need=("isocountry", lambda s: s[s!=""].nunique()),
    pests=("code_pest", lambda s: s[s!=""].nunique()),
    functions=("function_description", lambda s: s[s!=""].nunique()),
    first_need_year=("year_need", lambda s: pd.to_numeric(s, errors="coerce").min()),
    last_need_year=("year_need", lambda s: pd.to_numeric(s, errors="coerce").max()),
    top50_needs=("priority", lambda s: (s=="1").sum()),
    lower_priority_needs=("priority", lambda s: (s=="x").sum()),
    removal_needs=("priority", lambda s: (s=="0").sum()),
    missing_priority=("priority", lambda s: (s=="").sum()),
    official_points_recalc=("official_priority_points","sum"),
    status_populated=("status_description", lambda s: (s.str.strip()!="").sum()),
    resolved_status=("status_description", lambda s: s.str.lower().str.contains("resolved", na=False).sum()),
).reset_index()

# Official grouped totals by crop.
g["prioritytotal_num"] = pd.to_numeric(g["prioritytotal"], errors="coerce")
g["nbroccurence_num"] = pd.to_numeric(g["nbroccurence"], errors="coerce")
gg = g.groupby("code_crop", dropna=False).agg(
    grouped_crop_pest_pairs=("code_pest","size"),
    official_points_grouped=("prioritytotal_num","sum"),
    grouped_occurrences=("nbroccurence_num","sum"),
    grouped_max_pair_points=("prioritytotal_num","max"),
    grouped_max_pair_frequency=("nbroccurence_num","max"),
).reset_index()

# Minor/major status evidence by EPPO crop code.
minor = m.groupby("crop_eppo_code", dropna=False).agg(
    crop_status_records=("is_minor","size"),
    countries_with_crop_status=("country_name", lambda s: s[s!=""].nunique()),
    minor_country_records=("is_minor", lambda s: (s=="minor").sum()),
    major_country_records=("is_minor", lambda s: (s=="major").sum()),
    latest_crop_status_year=("last_update_year", lambda s: pd.to_numeric(s, errors="coerce").max()),
).reset_index().rename(columns={"crop_eppo_code":"code_crop"})
minor["minor_share_among_reported"] = (
    minor["minor_country_records"] /
    (minor["minor_country_records"] + minor["major_country_records"]).replace(0, np.nan)
)

p = crop.merge(gg, on="code_crop", how="left").merge(minor, on="code_crop", how="left")

# Validation of official scoring: detailed recalc should match grouped total for comparable records.
p["priority_points_difference"] = p["official_points_recalc"] - p["official_points_grouped"]
p["priority_points_match"] = p["priority_points_difference"].fillna(0).abs() < 1e-9

# Official-points rank is the primary ranking. Other columns remain descriptive, not fused yet.
p["official_points_rank"] = p["official_points_grouped"].rank(method="min", ascending=False)
p = p.sort_values(["official_points_grouped","countries_with_need","pests"], ascending=[False,False,False])

p.to_csv(OUT / "eumuda_crop_priority_profile.csv", index=False)
p.head(50).to_csv(OUT / "eumuda_top50_crops_by_official_points.csv", index=False)

validation = pd.DataFrame({
    "metric":[
        "crop_codes_with_needs","crops_points_match","crops_points_mismatch",
        "total_detailed_recalculated_points","total_grouped_points",
        "total_needs","total_grouped_crop_pest_pairs"
    ],
    "value":[
        len(p), int(p["priority_points_match"].sum()), int((~p["priority_points_match"]).sum()),
        float(p["official_points_recalc"].sum()), float(p["official_points_grouped"].sum()),
        int(p["needs"].sum()), int(p["grouped_crop_pest_pairs"].sum())
    ]
})
validation.to_csv(META / "eumuda_priority_scoring_validation.csv", index=False)

print(validation.to_string(index=False))
print("\nTOP 15 CROPS BY OFFICIAL EUMUDA POINTS")
print(p[["code_crop","crop_name","official_points_grouped","countries_with_need","pests","minor_share_among_reported"]].head(15).to_string(index=False))
