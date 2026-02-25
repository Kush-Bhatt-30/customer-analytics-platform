"""Silver to Gold transformation placeholder
"""
from pathlib import Path
import csv

SILVER_DIR = Path(__file__).resolve().parents[1] / "data" / "silver"
GOLD_DIR = Path(__file__).resolve().parents[1] / "data" / "gold"


def silver_to_gold():
    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    for f in SILVER_DIR.glob("*.csv"):
        out = GOLD_DIR / f.name
        with f.open("r", newline="") as fr, out.open("w", newline="") as fw:
            reader = csv.DictReader(fr)
            fieldnames = reader.fieldnames or []
            writer = csv.DictWriter(fw, fieldnames=fieldnames)
            writer.writeheader()
            for r in reader:
                # example aggregation placeholder
                writer.writerow(r)


if __name__ == "__main__":
    silver_to_gold()
