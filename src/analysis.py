from load_data import load_data, BASE_DIR


# Average rent
def average_rent(data):
    total = 0

    for apartment in data:
        total += apartment["rent"]

    return total / len(data)


# Average rent by district
def rent_by_district(data):
    groups = {}

    for apartment in data:
        district = apartment["city"] + " / " + apartment["district"]

        if district not in groups:
            groups[district] = []

        groups[district].append(apartment["rent"])

    result = {}

    for district in groups:
        result[district] = sum(groups[district]) / len(groups[district])

    return result


# Average rent by month
def rent_by_month(data):
    groups = {}

    for apartment in data:
        month = apartment["date"][:7]

        if month not in groups:
            groups[month] = []

        groups[month].append(apartment["rent"])

    result = {}

    for month in sorted(groups):
        result[month] = sum(groups[month]) / len(groups[month])

    return result


# Average rent per square meter
def average_price_per_meter(data):
    prices = []

    for apartment in data:
        area = apartment["size"] * 0.09290304

        if area > 0:
            price = apartment["rent"] / area
            prices.append(price)

    return sum(prices) / len(prices)


def main():
    data = load_data()

    districts = rent_by_district(data)
    months = rent_by_month(data)

    best_district = max(districts, key=districts.get)

    district1 = max(districts, key=districts.get)
    district2 = min(districts, key=districts.get)

    answers = []

    answers.append(f"Количество объявлений: {len(data)}")

    answers.append(
        f"Средняя стоимость аренды: {average_rent(data):.2f} INR"
    )

    answers.append(
        f"Самый дорогой район: {best_district}"
    )

    answers.append(
        f"Средняя аренда в нем: {districts[best_district]:.2f} INR"
    )

    answers.append("\nСредняя аренда по месяцам:")

    for month in months:
        answers.append(f"{month}: {months[month]:.2f} INR")

    answers.append("\nСравнение двух районов:")

    answers.append(
        f"{district1}: {districts[district1]:.2f} INR"
    )

    answers.append(
        f"{district2}: {districts[district2]:.2f} INR"
    )

    difference = districts[district1] - districts[district2]

    answers.append(f"Разница: {difference:.2f} INR")

    answers.append(
        f"\nСредняя аренда за 1 м2: "
        f"{average_price_per_meter(data):.2f} INR"
    )

    text = "\n".join(answers)

    print(text)

    result_path = BASE_DIR / "results" / "answers.txt"
    result_path.parent.mkdir(exist_ok=True)

    with open(result_path, "w", encoding="utf-8") as file:
        file.write(text)


if __name__ == "__main__":
    main()
