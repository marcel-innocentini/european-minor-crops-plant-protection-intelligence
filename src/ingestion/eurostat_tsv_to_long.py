from pathlib import Path
import hashlib
import json
import re
import gzip
import io
import pandas as pd
import numpy as np

ROOT = Path(r"C:\Users\Marcel\Documents\Projetos\european-minor-crops-plant-protection-intelligence")
RAW = ROOT / "data" / "raw" / "eurostat"
OUT = ROOT / "data" / "processed" / "eurostat"
META = ROOT / "data" / "metadata"

DATASETS = {
    "APRO_CPSH1": RAW / "apro_cpsh1_full.tsv",
    "APRO_CPNH1": RAW / "apro_cpnh1_full.tsv",
    "AEI_FM_SALPEST09": RAW / "aei_fm_salpest09_full.tsv",
    "AEI_PESTUSE": RAW / "aei_pestuse_full.tsv",
}

NUMBER_RE = re.compile(r"^([+-]?[0-9]+(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?)")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def write_deterministic_gzip_csv(df, path):
    with open(path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with io.TextIOWrapper(gz, encoding="utf-8", newline="") as txt:
                df.to_csv(txt, index=False, line_terminator="\n")

def normalize_dataset(dataset, path):
    df = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)
    df.columns = [str(c).strip() for c in df.columns]
    key_col = df.columns[0]
    dim_text = key_col.replace("\\TIME_PERIOD", "")
    dimensions = dim_text.split(",")

    keys = df[key_col].str.split(",", expand=True)
    if keys.shape[1] != len(dimensions):
        raise ValueError(f"{dataset}: dimension/key mismatch")
    keys.columns = dimensions

    time_cols = list(df.columns[1:])
    values = df[time_cols].copy()
    values.columns = [str(c).strip() for c in time_cols]
    frame = pd.concat([keys, values], axis=1)

    long = frame.melt(
        id_vars=dimensions,
        value_vars=list(values.columns),
        var_name="time_period",
        value_name="source_cell",
    )
    long["source_cell"] = long["source_cell"].astype(str).str.strip()
    long["is_missing"] = long["source_cell"].eq("") | long["source_cell"].str.startswith(":")

    number = long["source_cell"].str.extract(NUMBER_RE, expand=False)
    long["value"] = pd.to_numeric(number, errors="coerce")
    long.loc[long["is_missing"], "value"] = np.nan

    status = long["source_cell"].str.replace(
        r"^[+-]?[0-9]+(?:\.[0-9]+)?(?:[Ee][+-]?[0-9]+)?\s*", "", regex=True
    ).str.strip()
    status = status.where(~long["is_missing"], long["source_cell"].str.lstrip(":").str.strip())
    long["source_status"] = status.replace("", np.nan)
    long["dataset"] = dataset

    ordered = ["dataset"] + dimensions + ["time_period", "value", "source_status", "is_missing", "source_cell"]
    long = long[ordered]

    OUT.mkdir(parents=True, exist_ok=True)
    out_path = OUT / f"{dataset.lower()}_long.csv.gz"
    write_deterministic_gzip_csv(long, out_path)

    observed = int((~long["is_missing"]).sum())
    missing = int(long["is_missing"].sum())
    meta = {
        "dataset": dataset,
        "source_file": str(path),
        "source_sha256": sha256(path),
        "output_file": str(out_path),
        "output_sha256": sha256(out_path),
        "dimensions": dimensions,
        "period_min": str(long["time_period"].min()),
        "period_max": str(long["time_period"].max()),
        "rows": int(len(long)),
        "observed_cells": observed,
        "missing_or_suppressed_cells": missing,
        "observed_share": observed / len(long),
    }
    return meta

def main():
    META.mkdir(parents=True, exist_ok=True)
    results = []
    for dataset, path in DATASETS.items():
        print(f"Normalizing {dataset}...")
        result = normalize_dataset(dataset, path)
        results.append(result)
        print(json.dumps(result, indent=2))
    with open(META / "eurostat_normalization_manifest.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    main()
