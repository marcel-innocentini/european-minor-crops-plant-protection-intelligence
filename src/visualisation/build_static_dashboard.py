from pathlib import Path
import pandas as pd
import json

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
DASH=ROOT/"dashboard"
DASH.mkdir(parents=True,exist_ok=True)

priority=pd.read_csv(ROOT/"data/processed/eumuda_official_grouped_crop_profile.csv")
murpi=pd.read_csv(ROOT/"data/processed/murpi_experimental_ranked_complete_cases.csv")
country=pd.read_csv(ROOT/"tableau/country_need_summary.csv")
network=pd.read_csv(ROOT/"data/processed/crop_pest_network_edges.csv")

def recs(df,cols,n=None):
    x=df[cols].copy()
    if n: x=x.head(n)
    x=x.astype(object).where(pd.notna(x),None)
    return x.to_dict(orient="records")

priority15=recs(priority.sort_values("official_priority_points",ascending=False),
                ["code_crop","crop_name","official_priority_points","member_countries_count","unique_pests"],15)
murpi15=recs(murpi.sort_values("MURPI_equal5",ascending=False),
             ["eppo_crop_code","crop_name","MURPI_equal5","official_priority_points","median_annual_reported_area_ha","pesticide_use_data_coverage_share"],15)
scatter=recs(murpi.sort_values("official_priority_points",ascending=False),
             ["eppo_crop_code","crop_name","MURPI_equal5","official_priority_points","median_annual_reported_area_ha","minor_share_reported"])
countries=recs(country,["isocountry","country_name","reported_needs","unique_crops","unique_pests","top50_priorities"])
pests=(network.groupby(["code_pest","pest_scientific_name"],as_index=False)
       .agg(priority_points=("priority_points","sum"),crop_degree=("code_crop","nunique"))
       .sort_values(["priority_points","crop_degree"],ascending=False))
pest15=recs(pests,["code_pest","pest_scientific_name","priority_points","crop_degree"],15)

payload={
 "kpis":{"needs":6919,"grouped":3873,"crops":319,"pests":1272,"countries":26,"mapped_murpi":len(murpi)},
 "priority15":priority15,"murpi15":murpi15,"scatter":scatter,"countries":countries,"pest15":pest15
}
js=json.dumps(payload,ensure_ascii=False,allow_nan=False)

html="""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>European Minor Crops & Plant Protection Data Intelligence</title>
<script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
<style>
:root{--accent:#83c327;--dark:#18231a;--muted:#667085;--bg:#f4f7f3;--card:#fff}
*{box-sizing:border-box} body{margin:0;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:#18231a}
header{background:#fff;border-bottom:1px solid #dfe7dc;padding:24px 4vw} h1{margin:0;font-size:26px}
.subtitle{color:var(--muted);margin-top:7px;max-width:1000px} main{padding:22px 4vw 50px}
.kpis{display:grid;grid-template-columns:repeat(6,minmax(120px,1fr));gap:12px;margin-bottom:18px}
.card{background:var(--card);border:1px solid #dfe7dc;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,.035)}
.kpi{padding:16px}.kpi b{display:block;font-size:25px;color:#3d6d16}.kpi span{font-size:12px;color:var(--muted)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.plot{min-height:430px;padding:8px}
.note{padding:16px;margin-top:0;font-size:13px;line-height:1.55;color:#344054}
footer{padding:20px 4vw;color:#667085;font-size:12px}@media(max-width:900px){.grid{grid-template-columns:1fr}.kpis{grid-template-columns:repeat(2,1fr)}}
</style></head>
<body><header><h1>European Minor Crops & Plant Protection Data Intelligence</h1>
<div class="subtitle">Reproducible integration of public EUMUDA and EUROSTAT evidence. MURPI is experimental and not an official MUCF/EPPO metric.</div></header>
<main><div class="kpis" id="kpis"></div><div class="grid">
<div id="priority" class="card plot"></div><div id="murpi" class="card plot"></div>
<div id="scatter" class="card plot"></div><div id="map" class="card plot"></div>
<div id="pests" class="card plot"></div>
<div class="card note"><h3>Interpretation guardrails</h3>
<p><b>EUMUDA priority:</b> the grouped <code>prioritytotal</code> field is used as published. Country-level detailed records are not force-reconciled to grouped totals.</p>
<p><b>Production scale:</b> EUROSTAT <code>AR_THS_HA</code> is used for mapped individual/qualified crops. Aggregate categories are not forced to a single EPPO code.</p>
<p><b>Pesticide use:</b> missing reporting is not zero use. Sparse use data are retained as evidence coverage and excluded from the current MURPI score.</p>
<p><b>Minor/major status:</b> conflicting country records caused by crop qualifiers are labelled <code>mixed_by_qualifier</code>.</p></div></div></main>
<footer>Generated from public source snapshots acquired 2026-12-14. See project documentation for provenance, licensing and validation.</footer>
<script>
const D=__DATA__;
const accent="#6ea921", grid="#e8eee5";
const cards=[["Needs",D.kpis.needs],["Grouped needs",D.kpis.grouped],["Crop codes",D.kpis.crops],["Pest codes",D.kpis.pests],["Countries",D.kpis.countries],["MURPI complete",D.kpis.mapped_murpi]];
document.getElementById("kpis").innerHTML=cards.map(function(x){return '<div class="card kpi"><b>'+Number(x[1]).toLocaleString()+'</b><span>'+x[0]+'</span></div>';}).join("");
const common={paper_bgcolor:"white",plot_bgcolor:"white",font:{family:"Arial"},margin:{l:70,r:20,t:55,b:55}};
Plotly.newPlot("priority",[{type:"bar",orientation:"h",y:D.priority15.map(x=>x.crop_name).reverse(),x:D.priority15.map(x=>x.official_priority_points).reverse(),marker:{color:accent},customdata:D.priority15.map(x=>[x.code_crop,x.member_countries_count,x.unique_pests]).reverse(),hovertemplate:"%{y}<br>points=%{x}<br>EPPO=%{customdata[0]}<br>countries=%{customdata[1]}<br>pests=%{customdata[2]}<extra></extra>"}],Object.assign({},common,{title:"Top crops — official EUMUDA priority points",xaxis:{title:"Published priority points",gridcolor:grid},yaxis:{automargin:true}}),{responsive:true});
Plotly.newPlot("murpi",[{type:"bar",orientation:"h",y:D.murpi15.map(x=>x.crop_name).reverse(),x:D.murpi15.map(x=>x.MURPI_equal5).reverse(),marker:{color:accent},customdata:D.murpi15.map(x=>[x.eppo_crop_code,x.official_priority_points,x.median_annual_reported_area_ha]).reverse(),hovertemplate:"%{y}<br>MURPI=%{x:.1f}<br>EPPO=%{customdata[0]}<br>EUMUDA points=%{customdata[1]}<br>median annual reported area=%{customdata[2]:,.0f} ha<extra></extra>"}],Object.assign({},common,{title:"Experimental MURPI — equal-weight scenario",xaxis:{title:"Score (0–100)",range:[0,100],gridcolor:grid},yaxis:{automargin:true}}),{responsive:true});
Plotly.newPlot("scatter",[{type:"scatter",mode:"markers",x:D.scatter.map(x=>x.median_annual_reported_area_ha),y:D.scatter.map(x=>x.official_priority_points),text:D.scatter.map(x=>x.crop_name),customdata:D.scatter.map(x=>[x.eppo_crop_code,x.MURPI_equal5,x.minor_share_reported]),marker:{size:D.scatter.map(x=>8+12*(x.MURPI_equal5||0)/100),color:D.scatter.map(x=>x.MURPI_equal5),colorscale:"Greens",showscale:true,colorbar:{title:"MURPI"}},hovertemplate:"%{text}<br>EPPO=%{customdata[0]}<br>area=%{x:,.0f} ha<br>priority points=%{y}<br>MURPI=%{customdata[1]:.1f}<extra></extra>"}],Object.assign({},common,{title:"Production scale × reported protection priority",xaxis:{title:"Median annual reported area 2019–2024 (ha)",type:"log",gridcolor:grid},yaxis:{title:"Official EUMUDA priority points",gridcolor:grid}}),{responsive:true});
Plotly.newPlot("map",[{type:"choropleth",locationmode:"country names",locations:D.countries.map(x=>x.country_name),z:D.countries.map(x=>x.reported_needs),text:D.countries.map(x=>x.country_name),customdata:D.countries.map(x=>[x.unique_crops,x.unique_pests,x.top50_priorities]),colorscale:"Greens",colorbar:{title:"Needs"},hovertemplate:"%{text}<br>reported needs=%{z}<br>crops=%{customdata[0]}<br>pests=%{customdata[1]}<br>top-50 priorities=%{customdata[2]}<extra></extra>"}],Object.assign({},common,{title:"Reported individual EUMUDA needs by country",geo:{scope:"europe",showframe:false,showcoastlines:true,projection:{type:"mercator"}}}),{responsive:true});
Plotly.newPlot("pests",[{type:"bar",orientation:"h",y:D.pest15.map(x=>x.pest_scientific_name).reverse(),x:D.pest15.map(x=>x.priority_points).reverse(),marker:{color:accent},customdata:D.pest15.map(x=>[x.code_pest,x.crop_degree]).reverse(),hovertemplate:"%{y}<br>priority points=%{x}<br>EPPO=%{customdata[0]}<br>crop degree=%{customdata[1]}<extra></extra>"}],Object.assign({},common,{title:"Top pest hubs in crop–pest network",xaxis:{title:"Weighted priority degree",gridcolor:grid},yaxis:{automargin:true}}),{responsive:true});
</script></body></html>"""
html=html.replace("__DATA__",js)
(DASH/"index.html").write_text(html,encoding="utf-8")
(DASH/"README.md").write_text("# Static dashboard\n\nOpen index.html in a browser with internet access. Plotly JS is loaded from CDN; analytical data are embedded in the HTML.\n",encoding="utf-8")
print("dashboard",DASH/"index.html","bytes",(DASH/"index.html").stat().st_size)
