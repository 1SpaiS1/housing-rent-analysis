import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "source.csv"


def load_data():
    data = []

    with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            apartment = {
                "date": row["Posted On"],
                "rent": int(row["Rent"]),
                "size": float(row["Size"]),
                "district": row["Area Locality"],
                "city": row["City"]
            }

            data.append(apartment)

    return data


if __name__ == "__main__":
    data = load_data()

    print("Количество объявлений:", len(data))
    print("Первые три объявления:")

    for apartment in data[:3]:
        print(apartment)
