"""Bronze to Silver transformation placeholder
"""
from pathlib import Path
import csv

BRONZE_DIR = Path(__file__).resolve().parents[1] / "data" / "bronze"
SILVER_DIR = Path(__file__).resolve().parents[1] / "data" / "silver"


def bronze_to_silver():
    SILVER_DIR.mkdir(parents=True, exist_ok=True)
    for f in BRONZE_DIR.glob("*.csv"):
        out = SILVER_DIR / f.name
        with f.open("r", newline="") as fr, out.open("w", newline="") as fw:
            reader = csv.DictReader(fr)
            fieldnames = reader.fieldnames or []
            writer = csv.DictWriter(fw, fieldnames=fieldnames)
            writer.writeheader()
            for r in reader:
                # simple pass-through for placeholder
                writer.writerow(r)


if __name__ == "__main__":
    bronze_to_silver()
