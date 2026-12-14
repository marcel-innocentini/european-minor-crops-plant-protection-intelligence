from pathlib import Path
import pandas as pd
import numpy as np

ROOT=Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
f=pd.read_csv(ROOT/"data/processed/crop_country_pesticide_use_topclasses_2019_2024.csv",dtype=str,keep_default_na=False)
f["use_value"]=pd.to_numeric(f["use_value"],errors="coerce")
f["year"]=pd.to_numeric(f["year"],errors="coerce")
obs=f[f["use_value"].notna()].copy()

by_year=obs.groupby(["year","unit"],as_index=False).agg(
 records=("use_value","size"),
 countries=("eumuda_iso","nunique"),
 crops=("eppo_crop_code","nunique"),
 pesticide_classes=("pesticid","nunique"),
)
by_country=obs.groupby(["eumuda_iso","unit"],as_index=False).agg(
 records=("use_value","size"),
 years=("year","nunique"),
 crops=("eppo_crop_code","nunique"),
)
by_crop=obs.groupby(["eppo_crop_code","unit"],as_index=False).agg(
 records=("use_value","size"),
 countries=("eumuda_iso","nunique"),
 years=("year","nunique"),
)

by_year.to_csv(ROOT/"data/metadata/pesticide_use_coverage_by_year.csv",index=False)
by_country.to_csv(ROOT/"data/metadata/pesticide_use_coverage_by_country.csv",index=False)
by_crop.to_csv(ROOT/"data/metadata/pesticide_use_coverage_by_crop.csv",index=False)

print("OBSERVED TOP-CLASS USE RECORDS",len(obs))
print("\nBY YEAR/UNIT")
print(by_year.to_string(index=False))
print("\nCOUNTRY COVERAGE KG")
print(by_country[by_country["unit"]=="KG"].sort_values(["records"],ascending=False).to_string(index=False))
