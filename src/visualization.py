import matplotlib.pyplot as plt
import numpy as np

from load_data import load_data, BASE_DIR
from analysis import district_statistics, rent_by_period


CHARTS_DIR = BASE_DIR / "charts"
CHARTS_DIR.mkdir(exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 11


def save_chart(fig, filename):
    fig.tight_layout()

    fig.savefig(
        CHARTS_DIR / filename,
        dpi=180,
        bbox_inches="tight"
    )

    plt.close(fig)


def monthly_chart(data):
    periods = rent_by_period(data)

    fig, ax = plt.subplots(figsize=(13, 6))

    ax.plot(
        list(periods.keys()),
        list(periods.values()),
        marker="o",
        linewidth=2,
        color="royalblue"
    )

    ax.set_title(
        "Динамика стоимости аренды в Ростове-на-Дону"
    )

    ax.set_xlabel("Двухмесячный период")
    ax.set_ylabel("Среднее медианных цен, руб.")

    ax.tick_params(axis="x", rotation=45)
    ax.grid(alpha=0.3)

    save_chart(fig, "by_month.png")


def district_chart(data):
    statistics = district_statistics(data)

    names = sorted(
        statistics,
        key=lambda name: statistics[name]["rent"],
        reverse=True
    )

    values = [
        statistics[name]["rent"] for name in names
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.bar(
        names,
        values,
        color="steelblue"
    )

    ax.set_title(
        "Стоимость аренды по районам Ростова-на-Дону"
    )

    ax.set_xlabel("Административный район")
    ax.set_ylabel("Среднее медианных цен, руб.")

    ax.set_ylim(0, max(values) * 1.15)

    ax.bar_label(bars, fmt="%.0f")
    ax.tick_params(axis="x", rotation=35)
    ax.grid(axis="y", alpha=0.3)

    save_chart(fig, "by_district.png")


def histogram_chart(data):
    rents = [item["rent"] for item in data]

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(
        rents,
        bins=30,
        color="steelblue",
        edgecolor="white"
    )

    mean = sum(rents) / len(rents)

    ax.axvline(
        mean,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Среднее: {mean:.0f} руб."
    )

    ax.set_title(
        "Распределение медианных цен аренды"
    )

    ax.set_xlabel("Медианная стоимость аренды, руб.")
    ax.set_ylabel("Количество записей")

    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    save_chart(fig, "histogram.png")


def scatter_chart(data):
    distances = np.array([
        item["distance"] for item in data
    ])

    rents = np.array([
        item["rent"] for item in data
    ])

    fig, ax = plt.subplots(figsize=(11, 7))

    ax.scatter(
        distances,
        rents,
        color="royalblue",
        alpha=0.35,
        s=20,
        label="Географические участки за период"
    )

    slope, intercept = np.polyfit(
        distances, rents, 1
    )

    x = np.linspace(
        distances.min(),
        distances.max(),
        100
    )

    y = slope * x + intercept

    ax.plot(
        x,
        y,
        color="red",
        linewidth=2,
        label="Линия тренда"
    )

    correlation = np.corrcoef(
        distances, rents
    )[0, 1]

    ax.set_title(
        f"Расстояние до центра и аренда (r = {correlation:.3f})"
    )

    ax.set_xlabel("Расстояние до центра, км")
    ax.set_ylabel("Медианная стоимость аренды, руб.")

    ax.legend()
    ax.grid(alpha=0.3)

    save_chart(fig, "distance_price.png")


def price_meter_chart(data):
    statistics = district_statistics(data)

    names = [
        name for name in statistics
        if statistics[name]["price_per_meter"] is not None
    ]

    names.sort(
        key=lambda name: statistics[name]["price_per_meter"],
        reverse=True
    )

    values = [
        statistics[name]["price_per_meter"]
        for name in names
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    bars = ax.bar(
        names,
        values,
        color="seagreen"
    )

    ax.set_title(
        "Стоимость аренды квадратного метра по районам"
    )

    ax.set_xlabel("Административный район")
    ax.set_ylabel("Среднее медианных цен, руб./м2")

    ax.set_ylim(0, max(values) * 1.15)

    ax.bar_label(bars, fmt="%.0f")
    ax.tick_params(axis="x", rotation=35)
    ax.grid(axis="y", alpha=0.3)

    save_chart(fig, "district_price_meter.png")


def main():
    all_data = load_data()

    data = [
        item for item in all_data
        if len(item["months"]) == 2
        and item["district"] != "Не определен"
    ]

    monthly_chart(data)
    district_chart(data)
    histogram_chart(data)
    scatter_chart(data)
    price_meter_chart(data)

    print("Количество записей:", len(data))
    print("Все пять графиков успешно сохранены!")

    for path in sorted(CHARTS_DIR.glob("*.png")):
        print(path.name)


if __name__ == "__main__":
    main()
