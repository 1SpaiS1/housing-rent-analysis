import csv
import json
import ast
from collections import Counter
from pathlib import Path
from shapely.geometry import Point, shape

BASE_DIR = Path(__file__).resolve().parent.parent


def load_districts():
    path = BASE_DIR / "data" / "districts.geojson"

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    districts = {}

    for feature in data["features"]:
        name = feature["properties"]["district"]
        geometry = shape(feature["geometry"])

        if not geometry.is_valid:
            geometry = geometry.buffer(0)

        districts[name] = geometry

    if len(districts) != 8:
        raise ValueError("Необходимо получить все 8 районов")

    return districts


def find_district(boundary, districts):
    coordinates = ast.literal_eval(boundary)

    latitudes = []
    longitudes = []

    for rectangle in coordinates:
        for latitude, longitude in rectangle:
            latitudes.append(latitude)
            longitudes.append(longitude)

    latitude = (min(latitudes) + max(latitudes)) / 2
    longitude = (min(longitudes) + max(longitudes)) / 2

    point = Point(longitude, latitude)

    matches = []

    for name, geometry in districts.items():
        if geometry.covers(point):
            matches.append(name)

    if len(matches) == 1:
        return matches[0]

    return "Не определен"


def main():
    districts = load_districts()

    source = BASE_DIR / "data" / "source.csv"
    target = BASE_DIR / "data" / "source_with_districts.csv"

    counts = Counter()

    with open(source, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        fields = list(reader.fieldnames)

        if "district" not in fields:
            fields.append("district")

        with open(target, "w", encoding="utf-8", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=fields)
            writer.writeheader()

            for row in reader:
                district = find_district(
                    row["boundary"], districts
                )

                row["district"] = district

                counts[district] += 1

                writer.writerow(row)

    print("РАСПРЕДЕЛЕНИЕ ЗАПИСЕЙ ПО РАЙОНАМ")
    print("=" * 45)

    for name, count in sorted(counts.items()):
        print(f"{name}: {count}")

    print("\nВсего записей:", sum(counts.values()))
    print("Не определено:", counts["Не определен"])
    print("Файл сохранен:", target)


if __name__ == "__main__":
    main()
