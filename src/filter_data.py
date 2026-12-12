import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

source = BASE_DIR / "data" / "russia_real_estate.csv"
target = BASE_DIR / "data" / "rostov_rent.csv"

count = 0

with open(source, encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    with open(target, "w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            if row["city_name"] == "Rostov-on-Don":
                if row["category"] == "flat rent":
                    writer.writerow(row)
                    count += 1

print("Количество записей:", count)
print("Файл сохранен:", target)
