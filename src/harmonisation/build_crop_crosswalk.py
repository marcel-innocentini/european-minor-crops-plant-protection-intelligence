from pathlib import Path
import json
import re
import unicodedata
import pandas as pd

ROOT = Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
EURO_JSON = ROOT / "data" / "raw" / "eurostat" / "apro_cpsh1_by_year" / "apro_cpsh1_2024.json"
MM = ROOT / "data" / "interim" / "eumuda_minor_major_crops.csv"
NEEDS = ROOT / "data" / "interim" / "eumuda_detailed_public.csv"
OUT = ROOT / "data" / "processed"
META = ROOT / "data" / "metadata"

def norm(s):
    if s is None:
        return ""
    s = str(s).strip().lower()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"\([^)]*\)", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def singular_candidate(s):
    s = norm(s)
    words = s.split()
    if not words:
        return s
    w = words[-1]
    if w.endswith("ies") and len(w) > 4:
        w = w[:-3] + "y"
    elif w.endswith("oes") and len(w) > 4:
        w = w[:-2]
    elif w.endswith("ses") and len(w) > 4:
        w = w[:-2]
    elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        w = w[:-1]
    words[-1] = w
    return " ".join(words)

def extract_eurostat_crops():
    with open(EURO_JSON, "r", encoding="utf-8-sig") as f:
        j = json.load(f)
    cat = j["dimension"]["crops"]["category"]
    labels = cat.get("label", {})
    index = cat.get("index", {})
    codes = sorted(index.keys(), key=lambda k: index[k]) if isinstance(index, dict) else list(labels.keys())
    rows = [{"eurostat_crop_code": c, "eurostat_crop_label": labels.get(c, c)} for c in codes]
    return pd.DataFrame(rows)

def build_name_index():
    mm = pd.read_csv(MM, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    nd = pd.read_csv(NEEDS, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    rows = []
    for _, r in mm.iterrows():
        code = r.get("crop_eppo_code","").strip()
        if code:
            for field in ("common_name","prefname"):
                name = r.get(field,"").strip()
                if name:
                    rows.append((code,name,field))
    for _, r in nd.iterrows():
        code = r.get("code_crop","").strip()
        name = r.get("crop","").strip()
        if code and name:
            rows.append((code,name,"needs_common_name"))
    names = pd.DataFrame(rows, columns=["eppo_code","name","source_field"]).drop_duplicates()
    names["name_norm"] = names["name"].map(norm)
    names["name_singular"] = names["name"].map(singular_candidate)
    return names

def candidates_for(label, names):
    n = norm(label)
    exact = names[names["name_norm"] == n]
    exact_codes = sorted(set(exact["eppo_code"]))
    if exact_codes:
        return exact_codes, "exact_normalized_name"
    sn = singular_candidate(label)
    singular = names[names["name_singular"] == sn]
    singular_codes = sorted(set(singular["eppo_code"]))
    if singular_codes:
        return singular_codes, "singular_name_suggestion"
    return [], "unmatched"

def main():
    crops = extract_eurostat_crops()
    names = build_name_index()
    out = []
    for _, r in crops.iterrows():
        codes, method = candidates_for(r["eurostat_crop_label"], names)
        if not codes:
            status = "unmatched"
        elif len(codes) == 1 and method == "exact_normalized_name":
            status = "exact_candidate"
        elif len(codes) == 1:
            status = "rule_suggestion"
        else:
            status = "ambiguous"
        out.append({
            **r.to_dict(),
            "eppo_candidate_codes": "|".join(codes),
            "candidate_count": len(codes),
            "method": method,
            "status": status,
            "human_validated": False,
        })
    cw = pd.DataFrame(out)
    OUT.mkdir(parents=True, exist_ok=True)
    META.mkdir(parents=True, exist_ok=True)
    cw.to_csv(OUT / "eurostat_eppo_crop_crosswalk_candidates.csv", index=False)
    crops.to_csv(META / "eurostat_crop_codelist.csv", index=False)
    summary = cw.groupby(["status","method"]).size().reset_index(name="n")
    summary.to_csv(META / "crop_crosswalk_candidate_summary.csv", index=False)
    print(summary.to_string(index=False))
    print("TOTAL", len(cw))
    print("EXACT_UNIQUE", int((cw["status"]=="exact_candidate").sum()))
    print("RULE_SUGGESTION", int((cw["status"]=="rule_suggestion").sum()))
    print("AMBIGUOUS", int((cw["status"]=="ambiguous").sum()))
    print("UNMATCHED", int((cw["status"]=="unmatched").sum()))

if __name__ == "__main__":
    main()
