from pathlib import Path
import pandas as pd

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
d=pd.read_csv(ROOT/"data/interim/eumuda_detailed_public.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")
m=pd.read_csv(ROOT/"data/interim/eumuda_minor_major_crops.csv",dtype=str,keep_default_na=False,encoding="utf-8-sig")

pairs=d.loc[(d["country_name"]!="")&(d["isocountry"]!=""),["country_name","isocountry"]].drop_duplicates()
name_to_iso=dict(zip(pairs["country_name"],pairs["isocountry"]))

manual={
 "Austria":"AT","Belgium":"BE","Switzerland":"CH","Czech Republic":"CZ","Czechia":"CZ",
 "Germany":"DE","Denmark":"DK","Spain":"ES","Estonia":"EE","Finland":"FI","France":"FR",
 "United Kingdom":"GB","Great Britain":"GB","Greece":"GR","Hungary":"HU","Ireland":"IE",
 "Italy":"IT","Lithuania":"LT","Luxembourg":"LU","Latvia":"LV","Netherlands":"NL",
 "Norway":"NO","Poland":"PL","Portugal":"PT","Romania":"RO","Slovakia":"SK","Slovenia":"SI",
 "Sweden":"SE","Cyprus":"CY","North Macedonia":"MK","Macedonia":"MK","Iceland":"IS",
 "Liechtenstein":"LI","Malta":"MT"
}
name_to_iso.update(manual)

mm_names=sorted(set(x for x in m["country_name"] if x))
rows=[]
for name in mm_names:
    rows.append({"country_name":name,"eumuda_iso":name_to_iso.get(name,""),"mapping_source":"detailed_or_manual"})
out=pd.DataFrame(rows)
out.to_csv(ROOT/"data/processed/eumuda_country_crosswalk.csv",index=False)

# Eurostat uses EL for Greece and UK for United Kingdom.
estat=set(["BE","BG","CZ","DK","DE","EE","IE","EL","ES","FR","HR","IT","CY","LV","LT","LU","HU","MT","NL","AT","PL","PT","RO","SI","SK","FI","SE","IS","NO","CH","UK","BA","ME","MK","AL","RS","TR","XK"])
emap=pd.DataFrame(sorted(estat),columns=["eurostat_geo"])
emap["eumuda_iso"]=emap["eurostat_geo"].replace({"EL":"GR","UK":"GB"})
emap.to_csv(ROOT/"data/processed/eurostat_eumuda_country_crosswalk.csv",index=False)

print("minor/major country names",len(mm_names))
print(out.to_string(index=False))
print("unmapped",int((out["eumuda_iso"]=="").sum()))
