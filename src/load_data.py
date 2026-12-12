import csv
import ast
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "source.csv"


def get_zone(distance):
    if distance < 2:
        return "Центр"
    elif distance < 5:
        return "Ближняя зона"
    elif distance < 10:
        return "Средняя зона"
    else:
        return "Окраины"


def load_data():
    data = []

    with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row["prices_50"]:
                continue

            if not row["city_center_distance"]:
                continue

            distance = float(row["city_center_distance"]) / 1000

            apartment = {
                "cluster_id": row["cluster_id"],
                "months": ast.literal_eval(row["months"]),
                "rent": float(row["prices_50"]),
                "distance": distance,
                "zone": get_zone(distance),
                "price_per_meter": float(row["prices_50_meter"] or 0),
                "price_low": float(row["prices_25"] or row["prices_50"]),
                "price_high": float(row["prices_75"] or row["prices_50"]),
                "listings": int(float(row["property_listings_total"] or 0))
            }

            data.append(apartment)

    return data


if __name__ == "__main__":
    data = load_data()

    print("Количество записей:", len(data))
    print("Первые три записи:")

    for apartment in data[:3]:
        print(apartment)
