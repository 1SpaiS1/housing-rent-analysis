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
