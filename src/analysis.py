from load_data import load_data, BASE_DIR


def average(values):
    if not values:
        return None

    return sum(values) / len(values)


def format_value(value):
    if value is None:
        return "Нет данных"

    return f"{value:.2f}"


def average_rent(data):
    return average([item["rent"] for item in data])


def average_price_per_meter(data):
    values = []

    for item in data:
        price = item["price_per_meter"]

        if price is not None and price > 0:
            values.append(price)

    return average(values)


def average_price_spread(data):
    values = []

    for item in data:
        low = item["price_low"]
        high = item["price_high"]

        if low is not None and high is not None:
            values.append(high - low)

    return average(values)


def district_statistics(data):
    groups = {}

    for item in data:
        district = item["district"]

        if district == "Не определен":
            continue

        if district not in groups:
            groups[district] = []

        groups[district].append(item)

    result = {}

    for district, items in groups.items():
        result[district] = {
            "rent": average_rent(items),
            "price_per_meter": average_price_per_meter(items),
            "distance": average([
                item["distance"] for item in items
            ]),
            "spread": average_price_spread(items),
            "count": len(items)
        }

    return result


def rent_by_district(data):
    statistics = district_statistics(data)

    return {
        name: values["rent"]
        for name, values in statistics.items()
    }


def rent_by_period(data):
    groups = {}

    for item in data:
        if len(item["months"]) == 2:
            months = sorted(item["months"])
            period = months[0] + " / " + months[-1]

            if period not in groups:
                groups[period] = []

            groups[period].append(item["rent"])

    return {
        period: average(groups[period])
        for period in sorted(groups)
    }


def main():
    all_data = load_data()

    periods_data = [
        item for item in all_data
        if len(item["months"]) == 2
    ]

    data = [
        item for item in periods_data
        if item["district"] != "Не определен"
    ]

    districts = district_statistics(data)
    periods = rent_by_period(data)

    ranking = sorted(
        districts,
        key=lambda name: districts[name]["rent"],
        reverse=True
    )

    best = ranking[0]
    cheapest = ranking[-1]

    best_price = districts[best]["rent"]
    cheapest_price = districts[cheapest]["rent"]

    difference = best_price - cheapest_price
    percent = difference / cheapest_price * 100

    answers = []

    answers.append("АНАЛИЗ АРЕНДЫ ЖИЛЬЯ В РОСТОВЕ-НА-ДОНУ")
    answers.append("=" * 65)

    answers.append(f"\nВсего записей: {len(all_data)}")
    answers.append(f"Двухмесячных записей: {len(periods_data)}")
    answers.append(f"Записей для сравнения: {len(data)}")

    answers.append(
        f"Исключено записей: {len(periods_data) - len(data)}"
    )

    answers.append(
        f"\nСреднее медианных цен аренды: "
        f"{average_rent(data):.2f} руб."
    )

    answers.append("\nРЕЙТИНГ РАЙОНОВ ПО СТОИМОСТИ АРЕНДЫ")
    answers.append("-" * 65)

    for index, name in enumerate(ranking, start=1):
        stats = districts[name]

        answers.append(f"\n{index}. {name} район")
        answers.append(
            f"   Аренда: {stats['rent']:.2f} руб."
        )
        answers.append(
            f"   Цена за м2: "
            f"{format_value(stats['price_per_meter'])} руб."
        )
        answers.append(
            f"   Расстояние до центра: "
            f"{stats['distance']:.2f} км"
        )
        answers.append(
            f"   Межквартильный размах: "
            f"{format_value(stats['spread'])} руб."
        )
        answers.append(
            f"   Количество записей: {stats['count']}"
        )

    answers.append("\nСРАВНЕНИЕ РАЙОНОВ")
    answers.append("-" * 65)

    answers.append(
        f"Самый дорогой: {best} - {best_price:.2f} руб."
    )

    answers.append(
        f"Самый дешевый: {cheapest} - {cheapest_price:.2f} руб."
    )

    answers.append(f"Разница: {difference:.2f} руб.")
    answers.append(f"Разница в процентах: {percent:.2f}%")

    answers.append("\nДИНАМИКА АРЕНДЫ")
    answers.append("-" * 65)

    for period, price in periods.items():
        answers.append(f"{period}: {price:.2f} руб.")

    answers.append(
        f"\nСредняя цена за м2: "
        f"{format_value(average_price_per_meter(data))} руб."
    )

    answers.append(
        f"Средний межквартильный размах: "
        f"{format_value(average_price_spread(data))} руб."
    )

    text = "\n".join(answers)

    print(text)

    result_path = BASE_DIR / "results" / "answers.txt"
    result_path.parent.mkdir(exist_ok=True)

    with open(result_path, "w", encoding="utf-8") as file:
        file.write(text)


if __name__ == "__main__":
    main()
