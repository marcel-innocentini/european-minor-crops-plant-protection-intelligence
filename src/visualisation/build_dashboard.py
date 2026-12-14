from pathlib import Path
import pandas as pd
import json
import html

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
DETAIL=ROOT/"data/interim/eumuda_detailed_public.csv"
OUT=ROOT/"dashboard/index.html"

d=pd.read_csv(DETAIL,dtype=str,keep_default_na=False,encoding="utf-8-sig")
cols=["id_use_crop","code_crop","crop","code_pest","scientific_pest","pest","priority","year_need","area_of_use_description","function_description","country_name","isocountry","status_description","comments"]
records=d[cols].to_dict(orient="records")
payload=json.dumps(records,ensure_ascii=False,separators=(",",":"))

doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EMCP Intelligence Dashboard</title>
<style>
:root{{--green:#4f7f2b;--green2:#83c327;--ink:#17202a;--muted:#667085;--line:#e4e7ec;--bg:#f7f9f5;}}
*{{box-sizing:border-box}} body{{margin:0;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:var(--ink)}}
header{{background:#fff;border-bottom:1px solid var(--line);padding:22px 28px;position:sticky;top:0;z-index:5}}
h1{{margin:0;font-size:24px}} .subtitle{{color:var(--muted);margin-top:5px;font-size:13px}}
main{{padding:22px 28px;max-width:1600px;margin:auto}}
.panel{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:16px;box-shadow:0 1px 2px rgba(0,0,0,.03)}}
.filters{{display:grid;grid-template-columns:repeat(6,minmax(150px,1fr));gap:10px}}
label{{font-size:11px;font-weight:700;color:var(--muted);display:block;margin-bottom:4px;text-transform:uppercase;letter-spacing:.04em}}
select,input{{width:100%;padding:9px;border:1px solid #d0d5dd;border-radius:8px;background:#fff}}
.cards{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin:16px 0}}
.card{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px}}
.card .n{{font-size:28px;font-weight:700;color:var(--green)}} .card .k{{font-size:12px;color:var(--muted);margin-top:3px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.bar-row{{display:grid;grid-template-columns:150px 1fr 46px;gap:8px;align-items:center;margin:7px 0;font-size:12px}}
.bar{{height:13px;background:#e8f4dc;border-radius:999px;overflow:hidden}} .bar>span{{display:block;height:100%;background:var(--green2)}}
.tablewrap{{overflow:auto;max-height:560px;border:1px solid var(--line);border-radius:8px}}
table{{width:100%;border-collapse:collapse;font-size:12px;background:#fff}} th{{position:sticky;top:0;background:#f2f4f7;text-align:left;padding:8px;border-bottom:1px solid var(--line)}} td{{padding:7px 8px;border-bottom:1px solid #f0f1f3;vertical-align:top}}
.badge{{display:inline-block;padding:2px 6px;border-radius:999px;background:#eef6e7;color:#365c1e;font-weight:700}}
.note{{font-size:12px;color:var(--muted);line-height:1.45}}
button{{padding:9px 14px;border:0;border-radius:8px;background:var(--green);color:white;font-weight:700;cursor:pointer}}
@media(max-width:1000px){{.filters{{grid-template-columns:repeat(2,1fr)}}.cards{{grid-template-columns:repeat(2,1fr)}}.grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<header>
<h1>European Minor Crops & Plant Protection Data Intelligence</h1>
<div class="subtitle">EUMUDA public detailed needs explorer · reproducible project MVP · snapshot 2026-12-14</div>
</header>
<main>
<div class="panel">
<div class="filters">
<div><label>Country</label><select id="country"></select></div>
<div><label>Crop</label><select id="crop"></select></div>
<div><label>Pest / pathogen</label><select id="pest"></select></div>
<div><label>Function</label><select id="function"></select></div>
<div><label>Priority</label><select id="priority"></select></div>
<div><label>Year</label><select id="year"></select></div>
</div>
<div style="margin-top:12px"><button id="reset">Reset filters</button></div>
</div>

<div class="cards">
<div class="card"><div class="n" id="kNeeds">0</div><div class="k">Needs</div></div>
<div class="card"><div class="n" id="kCrops">0</div><div class="k">Crop EPPO codes</div></div>
<div class="card"><div class="n" id="kPests">0</div><div class="k">Pest EPPO codes</div></div>
<div class="card"><div class="n" id="kCountries">0</div><div class="k">Countries</div></div>
<div class="card"><div class="n" id="kPoints">0</div><div class="k">MUCF priority points (recalc.)</div></div>
</div>

<div class="grid">
<div class="panel"><h3>Top crops in current filter</h3><div id="cropBars"></div></div>
<div class="panel"><h3>Top pests/pathogens in current filter</h3><div id="pestBars"></div></div>
</div>

<div class="panel">
<h3>Filtered detailed needs</h3>
<div class="note">Priority semantics from the MUCF public explanation: 1 = national top-50 priority (4 points); x = lower priority (1 point); 0 = need to be removed (0 points). This dashboard does not reinterpret missing values as zero.</div>
<div class="tablewrap" style="margin-top:10px">
<table><thead><tr><th>Country</th><th>Crop</th><th>Crop code</th><th>Pest/pathogen</th><th>Pest code</th><th>Function</th><th>Priority</th><th>Year</th><th>Area</th><th>Status</th></tr></thead><tbody id="rows"></tbody></table>
</div>
</div>
<div class="panel note">
Source: MUCF/EUMUDA public Table of Needs endpoint. This is a scientific prototype, not an official MUCF or EPPO product. Data provenance and acquisition checksums are maintained in the project logs.
</div>
</main>
<script>
const DATA={payload};
const score={{"1":4,"x":1,"0":0,"":0}};
const els={{country:document.getElementById("country"),crop:document.getElementById("crop"),pest:document.getElementById("pest"),function:document.getElementById("function"),priority:document.getElementById("priority"),year:document.getElementById("year")}};

function esc(s){{return String(s??"").replace(/[&<>"']/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));}}
function uniq(field,labelField){{
 const m=new Map(); DATA.forEach(r=>{{let v=r[field]; if(v&&!m.has(v))m.set(v,labelField?(r[labelField]||v):v);}});
 return [...m.entries()].sort((a,b)=>String(a[1]).localeCompare(String(b[1])));
}}
function populate(el,items,allLabel){{
 el.innerHTML='<option value="">'+allLabel+'</option>'+items.map(([v,l])=>'<option value="'+esc(v)+'">'+esc(l)+'</option>').join('');
}}
populate(els.country,uniq("isocountry","country_name"),"All countries");
populate(els.crop,uniq("code_crop","crop"),"All crops");
populate(els.pest,uniq("code_pest","scientific_pest"),"All pests/pathogens");
populate(els.function,uniq("function_description"),"All functions");
populate(els.priority,[["1","1 · top-50"],["x","x · lower priority"],["0","0 · remove"]],"All priorities");
populate(els.year,uniq("year_need").sort((a,b)=>b[0]-a[0]),"All years");

function filtered(){{
 return DATA.filter(r=>
  (!els.country.value||r.isocountry===els.country.value)&&
  (!els.crop.value||r.code_crop===els.crop.value)&&
  (!els.pest.value||r.code_pest===els.pest.value)&&
  (!els.function.value||r.function_description===els.function.value)&&
  (!els.priority.value||r.priority===els.priority.value)&&
  (!els.year.value||r.year_need===els.year.value)
 );
}}
function setK(id,v){{document.getElementById(id).textContent=Number(v).toLocaleString();}}
function bars(target,data,labelKey,countKey){{
 const box=document.getElementById(target); if(!data.length){{box.innerHTML='<div class="note">No data.</div>';return;}}
 const max=Math.max(...data.map(x=>x[countKey]));
 box.innerHTML=data.slice(0,12).map(x=>'<div class="bar-row"><div title="'+esc(x[labelKey])+'">'+esc(x[labelKey]).slice(0,24)+'</div><div class="bar"><span style="width:'+(100*x[countKey]/max).toFixed(1)+'%"></span></div><div>'+x[countKey]+'</div></div>').join('');
}}
function topCounts(rows,key,labelKey){{
 const m=new Map(); rows.forEach(r=>{{const k=r[key]; if(!k)return; if(!m.has(k))m.set(k,{{label:r[labelKey]||k,n:0}}); m.get(k).n++;}});
 return [...m.values()].map(x=>({{label:x.label,n:x.n}})).sort((a,b)=>b.n-a.n);
}}
function render(){{
 const r=filtered();
 setK("kNeeds",r.length);
 setK("kCrops",new Set(r.map(x=>x.code_crop).filter(Boolean)).size);
 setK("kPests",new Set(r.map(x=>x.code_pest).filter(Boolean)).size);
 setK("kCountries",new Set(r.map(x=>x.isocountry).filter(Boolean)).size);
 setK("kPoints",r.reduce((a,x)=>a+(score[x.priority]||0),0));
 bars("cropBars",topCounts(r,"code_crop","crop"),"label","n");
 bars("pestBars",topCounts(r,"code_pest","scientific_pest"),"label","n");
 document.getElementById("rows").innerHTML=r.slice(0,1000).map(x=>'<tr>'+
 '<td>'+esc(x.country_name)+'</td><td>'+esc(x.crop)+'</td><td><span class="badge">'+esc(x.code_crop)+'</span></td>'+
 '<td>'+esc(x.scientific_pest||x.pest)+'</td><td><span class="badge">'+esc(x.code_pest)+'</span></td>'+
 '<td>'+esc(x.function_description)+'</td><td>'+esc(x.priority)+'</td><td>'+esc(x.year_need)+'</td>'+
 '<td>'+esc(x.area_of_use_description)+'</td><td>'+esc(x.status_description)+'</td></tr>').join('');
}}
Object.values(els).forEach(e=>e.addEventListener("change",render));
document.getElementById("reset").addEventListener("click",()=>{{Object.values(els).forEach(e=>e.value="");render();}});
render();
</script>
</body></html>'''
OUT.write_text(doc,encoding="utf-8")
print("dashboard",OUT,"bytes",OUT.stat().st_size,"records",len(records))
