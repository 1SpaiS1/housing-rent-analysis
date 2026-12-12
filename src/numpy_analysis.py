import numpy as np
from load_data import load_data


def main():
    all_data = load_data()

    data = [
        item for item in all_data
        if len(item["months"]) == 2
        and item["district"] != "Не определен"
    ]

    rents = np.array([
        item["rent"] for item in data
    ])

    print("АНАЛИЗ С ПОМОЩЬЮ NUMPY")
    print("=" * 50)

    print("Размер массива:", rents.shape)

    print("Средняя аренда:",
          round(rents.mean(), 2), "руб.")

    print("Максимальная аренда:",
          rents.max(), "руб.")

    print("Минимальная аренда:",
          rents.min(), "руб.")

    print("Стандартное отклонение:",
          round(rents.std(), 2), "руб.")

    mask = rents > rents.mean()

    above_average = rents[mask]

    print("\nЗаписей с ценой выше средней:",
          len(above_average))

    print("Доля записей выше средней:",
          round(len(above_average) / len(rents) * 100, 2),
          "%")

    table = np.array([
        [item["distance"], item["rent"]]
        for item in data
    ])

    print("\nРазмер двумерного массива:", table.shape)

    print("Первые три строки:")
    print(table[:3, :2])

    distances = table[:, 0]
    prices = table[:, 1]

    correlation = np.corrcoef(distances, prices)[0, 1]

    print("\nКорреляция расстояния и аренды:",
          round(correlation, 3))

    districts = np.array([
        item["district"] for item in data
    ])

    print("\nСРЕДНЯЯ АРЕНДА ПО РАЙОНАМ")

    for district in np.unique(districts):
        district_mask = districts == district
        district_rents = rents[district_mask]

        print(
            district + ":",
            round(district_rents.mean(), 2),
            "руб."
        )


if __name__ == "__main__":
    main()
