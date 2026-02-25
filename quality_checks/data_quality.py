"""Simple data quality checks placeholder
"""
import csv
from pathlib import Path

GOLD_DIR = Path(__file__).resolve().parents[1] / "data" / "gold"


def check_not_empty(file_path: str) -> bool:
    p = Path(file_path)
    if not p.exists():
        return False
    with p.open("r", newline="") as f:
        reader = csv.reader(f)
        return any(True for _ in reader)


if __name__ == "__main__":
    print(check_not_empty(GOLD_DIR / "orders.csv"))
