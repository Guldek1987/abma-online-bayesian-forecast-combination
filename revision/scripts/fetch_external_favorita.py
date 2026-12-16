"""Download the external validation panel (Corporación Favorita, daily sales by store and product family).

Source: Hugging Face dataset autogluon/fev_datasets, configuration favorita_stores, daily frequency
(a redistribution of the Kaggle "Store Sales - Time Series Forecasting" data of Corporación Favorita).
The file is stored unchanged in Data/External/favorita_stores/ and recorded with its URL, UTC time,
size and SHA-256 in Manifests/download_log.csv and Manifests/dataset_manifest.csv.
Run once from the project root: python Scripts/fetch_external_favorita.py
"""
import csv
import hashlib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://huggingface.co/datasets/autogluon/fev_datasets/resolve/main/favorita_stores/1D/train-00000-of-00001.parquet"
TARGET = ROOT / "Data" / "External" / "favorita_stores" / "favorita_stores_1D.parquet"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    if TARGET.exists():
        raise SystemExit(f"{TARGET} exists; raw files are never overwritten")
    with urllib.request.urlopen(URL, timeout=120) as response:
        payload = response.read()
    TARGET.write_bytes(payload)
    sha = hashlib.sha256(payload).hexdigest()
    utc = datetime.now(timezone.utc).isoformat(timespec="seconds")
    row = {"dataset": "Corporación Favorita store sales (daily, store × product family)", "role": "external validation (never used for development)",
           "file": str(TARGET.relative_to(ROOT)), "source_url": URL, "retrieved_utc": utc, "size_bytes": len(payload), "sha256": sha,
           "license": "other (redistribution of Kaggle competition data; original terms of Corporación Favorita / Kaggle apply)",
           "version": "autogluon/fev_datasets, configuration favorita_stores, frequency 1D"}
    for name, fields in (("download_log.csv", ["source_url", "file", "retrieved_utc", "size_bytes", "sha256"]), ("dataset_manifest.csv", list(row))):
        path = ROOT / "Manifests" / name
        new = not path.exists()
        with path.open("a", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            if new:
                writer.writeheader()
            writer.writerow({k: row[k] for k in fields})
    print(f"{TARGET.relative_to(ROOT)}: {len(payload):,} bytes, sha256 {sha}")


if __name__ == "__main__":
    main()
