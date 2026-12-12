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
