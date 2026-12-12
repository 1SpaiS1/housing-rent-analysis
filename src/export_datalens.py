import csv
from load_data import load_data, BASE_DIR


def main():
    data = [
        item for item in load_data()
        if len(item["months"]) == 2
        and item["district"] != "Не определен"
    ]

    path = BASE_DIR / "data" / "datalens.csv"

    fields = [
        "cluster_id",
        "district",
        "date",
        "period",
        "rent",
        "price_per_meter",
        "distance",
        "price_low",
        "price_high",
        "listings"
    ]

    with open(path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for item in data:
            months = sorted(item["months"])

            writer.writerow({
                "cluster_id": item["cluster_id"],
                "district": item["district"],
                "date": months[0] + "-01",
                "period": months[0] + " / " + months[1],
                "rent": item["rent"],
                "price_per_meter": item["price_per_meter"],
                "distance": item["distance"],
                "price_low": item["price_low"],
                "price_high": item["price_high"],
                "listings": item["listings"]
            })

    print("Количество записей:", len(data))
    print("CSV для DataLens:", path)


if __name__ == "__main__":
    main()
