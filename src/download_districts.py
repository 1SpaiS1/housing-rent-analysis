import json
import time
import urllib.request
import urllib.parse
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

districts = [
    "Ворошиловский",
    "Железнодорожный",
    "Кировский",
    "Ленинский",
    "Октябрьский",
    "Первомайский",
    "Пролетарский",
    "Советский"
]

features = []

for district in districts:
    print("Загрузка:", district)

    params = urllib.parse.urlencode({
        "q": district + " район, Ростов-на-Дону, Россия",
        "format": "jsonv2",
        "polygon_geojson": 1
    })

    url = "https://nominatim.openstreetmap.org/search?" + params

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "HousingRentStudentProject/1.0"
        }
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        results = json.load(response)

    found = False

    for result in results:
        geometry = result.get("geojson", {})
        name = result.get("display_name", "")

        if (
            district + " район" in name
            and "Ростов-на-Дону" in name
            and geometry.get("type") in ["Polygon", "MultiPolygon"]
        ):
            features.append({
                "type": "Feature",
                "properties": {
                    "district": district,
                    "osm_id": result.get("osm_id"),
                    "osm_type": result.get("osm_type")
                },
                "geometry": geometry
            })

            print("Получен:", name)
            found = True
            break

    if not found:
        print("Границы не найдены:", district)

    time.sleep(2)

geojson = {
    "type": "FeatureCollection",
    "features": features
}

path = BASE_DIR / "data" / "districts.geojson"

with open(path, "w", encoding="utf-8") as file:
    json.dump(geojson, file, ensure_ascii=False)

print("\nПолучено районов:", len(features))
print("Файл сохранен:", path)
