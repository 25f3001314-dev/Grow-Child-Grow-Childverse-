"""Read the CSV files in data/."""
import csv
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent


def rows(name):
    with open(HOME / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def column(table, key):
    """One column as numbers. An empty cell becomes nan."""
    return [float(r[key]) if r[key] else float("nan") for r in table]


def totals():
    return {r["name"]: float(r["value"]) for r in rows("totals.csv")}
