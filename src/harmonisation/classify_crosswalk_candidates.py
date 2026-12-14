from pathlib import Path
import pandas as pd
import re

ROOT = Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
INFILE = ROOT / "data" / "processed" / "eurostat_eppo_crop_crosswalk_candidates.csv"
OUT = ROOT / "data" / "processed"
META = ROOT / "data" / "metadata"

df = pd.read_csv(INFILE, dtype=str, keep_default_na=False)

codes = df["eurostat_crop_code"].tolist()

def has_child(code):
    # Conservative hierarchy: direct string prefix only.
    # Combined codes containing _ or - are not used as parents by this rule.
    if "_" in code or "-" in code:
        return False
    return any(c != code and c.startswith(code) for c in codes)

def composite_label(label):
    l = label.lower().strip()
    signals = [
        "other ", " n.e.c", "mixture", " and ", "excluding rough",
        "fruits, berries", "fresh vegetables", "dry pulses and protein crops",
        "plants harvested green", "permanent crops for human consumption",
        "flowers and ornamental", "seeds and seedlings",
        "temporary grasses and grazings", "pome fruits", "stone fruits",
        "small citrus fruits", "nuts", "berries (excluding", "root, tuber and bulb vegetables",
        "leafy and stalked vegetables", "vegetables cultivated for fruit",
        "industrial crops", "fibre crops", "oilseeds", "root crops",
        "permanent crops", "arable land", "agricultural area", "fallow land",
        "grassland", "pastures and meadows", "nurseries", "kitchen gardens",
        "cultivated mushrooms"
    ]
    return any(s in l for s in signals)

df["is_parent_code"] = df["eurostat_crop_code"].map(has_child)
df["composite_label"] = df["eurostat_crop_label"].map(composite_label)
df["granularity"] = "individual_or_qualified"
df.loc[df["is_parent_code"], "granularity"] = "aggregate_parent"
df.loc[(~df["is_parent_code"]) & df["composite_label"], "granularity"] = "aggregate_or_composite"

def tier(row):
    if row["granularity"] != "individual_or_qualified":
        return "AGGREGATE_NO_DIRECT_EPPO"
    if row["status"] == "exact_candidate":
        return "T1_EXACT_UNIQUE"
    if row["status"] == "rule_suggestion":
        return "T2_SINGULAR_UNIQUE"
    if row["status"] == "ambiguous":
        return "T3_AMBIGUOUS"
    return "T4_UNMATCHED_INDIVIDUAL"

df["mapping_tier"] = df.apply(tier, axis=1)
df["publication_eligible_without_review"] = df["mapping_tier"].eq("T1_EXACT_UNIQUE")
df["provisional_analysis_eligible"] = df["mapping_tier"].isin(["T1_EXACT_UNIQUE","T2_SINGULAR_UNIQUE"])

# Keep T2 as provisional only, never silently human-validated.
df["validation_note"] = ""
df.loc[df["mapping_tier"]=="T1_EXACT_UNIQUE","validation_note"] = "Unique exact normalized-name candidate; publication-eligible rule match."
df.loc[df["mapping_tier"]=="T2_SINGULAR_UNIQUE","validation_note"] = "Unique singular/plural rule candidate; provisional until explicit review."
df.loc[df["mapping_tier"]=="T3_AMBIGUOUS","validation_note"] = "Multiple EPPO candidates; explicit review required."
df.loc[df["mapping_tier"]=="T4_UNMATCHED_INDIVIDUAL","validation_note"] = "No deterministic candidate; manual/controlled-vocabulary review required."
df.loc[df["mapping_tier"]=="AGGREGATE_NO_DIRECT_EPPO","validation_note"] = "Aggregate/composite Eurostat category; do not force a single EPPO code."

df.to_csv(OUT / "eurostat_eppo_crosswalk_classified.csv", index=False)

review = df[df["mapping_tier"].isin(["T2_SINGULAR_UNIQUE","T3_AMBIGUOUS","T4_UNMATCHED_INDIVIDUAL"])].copy()
review["review_decision"] = ""
review["validated_eppo_code"] = ""
review["review_comment"] = ""
review.to_csv(OUT / "eurostat_eppo_crosswalk_review_queue.csv", index=False)

summary = df.groupby(["granularity","mapping_tier"]).size().reset_index(name="n")
summary.to_csv(META / "crop_crosswalk_classification_summary.csv", index=False)
print(summary.to_string(index=False))
print("review_queue", len(review))
