import csv
import ast
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "source_with_districts.csv"


def optional_float(value):
    if value:
        return float(value)

    return None


def load_data():
    data = []

    with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row["prices_50"]:
                continue

            if not row["city_center_distance"]:
                continue

            apartment = {
                "cluster_id": row["cluster_id"],
                "months": ast.literal_eval(row["months"]),
                "district": row["district"],
                "rent": float(row["prices_50"]),
                "distance": float(row["city_center_distance"]) / 1000,
                "price_per_meter": optional_float(row["prices_50_meter"]),
                "price_low": optional_float(row["prices_25"]),
                "price_high": optional_float(row["prices_75"]),
                "listings": int(float(row["property_listings_total"] or 0))
            }

            data.append(apartment)

    return data


if __name__ == "__main__":
    data = load_data()

    print("Количество записей:", len(data))

    for apartment in data[:3]:
        print(apartment)
