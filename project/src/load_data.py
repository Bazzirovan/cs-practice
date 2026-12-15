import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
SOURCE = PROJECT_DIR / "data" / "source.csv"
NO_DATE = "0000-00-00 00:00:00"


def load_maps(path=SOURCE):
    # Читает по одной карте на строку и преобразует нужные поля.
    maps = []
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            year = None
            if row["Timestamp"] != NO_DATE:
                year = int(row["Timestamp"][:4])
            maps.append({
                "name": row["Map"],
                "category": row["Server"],
                "points": int(row["Points"]),
                "stars": int(row["Stars"]),
                "year": year,
            })
    return maps
