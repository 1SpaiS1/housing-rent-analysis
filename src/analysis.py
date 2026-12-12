from load_data import load_data, BASE_DIR


def average_rent(data):
    total = 0

    for item in data:
        total += item["rent"]

    return total / len(data)


def rent_by_zone(data):
    groups = {}

    for item in data:
        zone = item["zone"]

        if zone not in groups:
            groups[zone] = []

        groups[zone].append(item["rent"])

    result = {}

    for zone in groups:
        result[zone] = sum(groups[zone]) / len(groups[zone])

    return result


def rent_by_period(data):
    groups = {}

    for item in data:
        if len(item["months"]) == 2:
            months = sorted(item["months"])
            period = months[0] + " / " + months[-1]

            if period not in groups:
                groups[period] = []

            groups[period].append(item["rent"])

    result = {}

    for period in sorted(groups):
        result[period] = sum(groups[period]) / len(groups[period])

    return result


def average_price_per_meter(data):
    prices = []

    for item in data:
        if item["price_per_meter"] > 0:
            prices.append(item["price_per_meter"])

    return sum(prices) / len(prices)


def average_price_spread(data):
    spreads = []

    for item in data:
        spread = item["price_high"] - item["price_low"]
        spreads.append(spread)

    return sum(spreads) / len(spreads)


def main():
    all_data = load_data()

    data = []

    for item in all_data:
        if len(item["months"]) == 2:
            data.append(item)

    zones = rent_by_zone(data)
    periods = rent_by_period(data)

    best_zone = max(zones, key=zones.get)
    cheapest_zone = min(zones, key=zones.get)

    answers = []

    answers.append("АНАЛИЗ АРЕНДЫ ЖИЛЬЯ В РОСТОВЕ-НА-ДОНУ")
    answers.append("=" * 50)

    answers.append(f"\nВсего записей в CSV: {len(all_data)}")
    answers.append(f"Записей за двухмесячные периоды: {len(data)}")

    answers.append(
        f"\nСреднее медианных цен аренды: "
        f"{average_rent(data):.2f} руб."
    )

    answers.append(f"\nСамая дорогая зона: {best_zone}")
    answers.append(f"Средняя цена: {zones[best_zone]:.2f} руб.")

    answers.append("\nСредняя медианная аренда по зонам:")

    for zone in zones:
        answers.append(f"{zone}: {zones[zone]:.2f} руб.")

    answers.append("\nСредняя медианная аренда по периодам:")

    for period in periods:
        answers.append(f"{period}: {periods[period]:.2f} руб.")

    answers.append("\nСравнение двух зон:")

    answers.append(
        f"{best_zone}: {zones[best_zone]:.2f} руб."
    )

    answers.append(
        f"{cheapest_zone}: {zones[cheapest_zone]:.2f} руб."
    )

    difference = zones[best_zone] - zones[cheapest_zone]

    answers.append(f"Разница: {difference:.2f} руб.")

    answers.append(
        f"\nСреднее медианных цен за 1 м2: "
        f"{average_price_per_meter(data):.2f} руб."
    )

    answers.append(
        f"Средний межквартильный размах цен: "
        f"{average_price_spread(data):.2f} руб."
    )

    text = "\n".join(answers)

    print(text)

    result_path = BASE_DIR / "results" / "answers.txt"
    result_path.parent.mkdir(exist_ok=True)

    with open(result_path, "w", encoding="utf-8") as file:
        file.write(text)


if __name__ == "__main__":
    main()
