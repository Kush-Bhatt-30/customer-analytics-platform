"""Simple batch ingestion placeholder
"""
import csv
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"
BRONZE_DIR = Path(__file__).resolve().parents[2] / "data" / "bronze"


def ingest_orders(source_csv: str):
    """Reads orders from a CSV and writes them to the raw directory."""
    src = Path(source_csv)
    if not src.exists():
        raise FileNotFoundError(f"Source file not found: {src}")

    BRONZE_DIR.mkdir(parents=True, exist_ok=True)
    out_path = BRONZE_DIR / src.name

    with src.open("r", newline="") as fr, out_path.open("w", newline="") as fw:
        reader = csv.reader(fr)
        writer = csv.writer(fw)
        for row in reader:
            writer.writerow(row)


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: ingest_orders.py <source_csv>")
    else:
        ingest_orders(sys.argv[1])
