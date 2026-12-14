from pathlib import Path
import pandas as pd
import re, html, unicodedata

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
QUEUE=ROOT/"data/processed/eurostat_eppo_crosswalk_review_queue.csv"
PAGES=ROOT/"data/raw/eppo/t2_validation"
OUT=ROOT/"data/processed"
META=ROOT/"data/metadata"

def strip_tags(s):
    return re.sub(r"<[^>]+>"," ",s)

def norm(s):
    s=html.unescape(str(s))
    s=re.sub(r"\([^)]*\)"," ",s)
    s=unicodedata.normalize("NFKD",s.lower())
    s="".join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r"[^a-z0-9]+"," ",s)
    return re.sub(r"\s+"," ",s).strip()

def singular_phrase(s):
    words=norm(s).split()
    if not words: return ""
    w=words[-1]
    irregular={"potatoes":"potato","tomatoes":"tomato"}
    if w in irregular: w=irregular[w]
    elif w.endswith("ies") and len(w)>4: w=w[:-3]+"y"
    elif w.endswith("oes") and len(w)>4: w=w[:-2]
    elif w.endswith("ses") and len(w)>4: w=w[:-2]
    elif w.endswith("s") and not w.endswith("ss") and len(w)>3: w=w[:-1]
    words[-1]=w
    return " ".join(words)

def parse_page(code):
    text=(PAGES/(code+".html")).read_text(encoding="utf-8",errors="ignore")
    titlem=re.search(r"<title>(.*?)\|\s*EPPO Global Database</title>",text,re.I|re.S)
    title=html.unescape(strip_tags(titlem.group(1))).strip() if titlem else ""
    pm=re.search(r"<strong>Preferred name:</strong>\s*(.*?)\s*</li>",text,re.I|re.S)
    preferred=html.unescape(strip_tags(pm.group(1))).strip() if pm else ""
    tm=re.search(r'<table id="tbcommon".*?</table>',text,re.I|re.S)
    table=tm.group(0) if tm else ""
    commons=[]
    for row in re.findall(r"<tr>(.*?)</tr>",table,re.I|re.S):
        cells=re.findall(r"<td[^>]*>(.*?)</td>",row,re.I|re.S)
        if len(cells)>=2:
            name=html.unescape(strip_tags(cells[0])).strip()
            lang=html.unescape(strip_tags(cells[1])).strip()
            if lang.lower()=="english" and name:
                commons.append(name)
    return title,preferred,list(dict.fromkeys(commons))

q=pd.read_csv(QUEUE,dtype=str,keep_default_na=False)
q=q[q["mapping_tier"]=="T2_SINGULAR_UNIQUE"].copy()
rows=[]
for _,r in q.iterrows():
    code=r["eppo_candidate_codes"]
    title,preferred,commons=parse_page(code)
    target=singular_phrase(r["eurostat_crop_label"])
    common_norm=[singular_phrase(x) for x in commons]
    if target in common_norm:
        evidence="exact_common_name"
        decision="PROMOTE_T2_VALIDATED"
    elif any(target and (target in c.split() or c.endswith(" "+target) or c.startswith(target+" ")) for c in common_norm):
        evidence="common_name_contains_target"
        decision="SUPPORTED_REVIEW_REQUIRED"
    else:
        evidence="no_direct_common_name_match"
        decision="KEEP_PROVISIONAL"
    rows.append({
        "eurostat_crop_code":r["eurostat_crop_code"],
        "eurostat_crop_label":r["eurostat_crop_label"],
        "eppo_code":code,
        "eppo_preferred_name":preferred,
        "eppo_english_common_names":" | ".join(commons),
        "normalized_eurostat_target":target,
        "evidence_class":evidence,
        "decision":decision,
        "eppo_public_url":f"https://gd.eppo.int/taxon/{code}",
    })

ev=pd.DataFrame(rows)
ev.to_csv(META/"eppo_t2_public_validation_evidence.csv",index=False)

full=pd.read_csv(ROOT/"data/processed/eurostat_eppo_crosswalk_classified.csv",dtype=str,keep_default_na=False)
full["validated_eppo_code"]=""
full["validation_evidence_class"]=""
full["validation_evidence_url"]=""
full["mapping_status_v2"]=full["mapping_tier"]
t1=full["mapping_tier"]=="T1_EXACT_UNIQUE"
full.loc[t1,"validated_eppo_code"]=full.loc[t1,"eppo_candidate_codes"]
full.loc[t1,"mapping_status_v2"]="T1_VALIDATED_EXACT"

emap=ev.set_index("eurostat_crop_code").to_dict("index")
for i,r in full.iterrows():
    code=r["eurostat_crop_code"]
    if code not in emap: continue
    e=emap[code]
    full.at[i,"validation_evidence_class"]=e["evidence_class"]
    full.at[i,"validation_evidence_url"]=e["eppo_public_url"]
    if e["decision"]=="PROMOTE_T2_VALIDATED":
        full.at[i,"validated_eppo_code"]=e["eppo_code"]
        full.at[i,"mapping_status_v2"]="T2_VALIDATED_EPPO_COMMON_NAME"
    else:
        full.at[i,"mapping_status_v2"]="T2_PUBLIC_EVIDENCE_REVIEW"

full.to_csv(OUT/"eurostat_eppo_crosswalk_v2.csv",index=False)
print(ev[["eurostat_crop_code","eurostat_crop_label","eppo_code","eppo_english_common_names","evidence_class","decision"]].to_string(index=False))
print("\nDECISIONS")
print(ev["decision"].value_counts().to_string())
print("\nValidated mapping counts v2")
print(full["mapping_status_v2"].value_counts().to_string())
