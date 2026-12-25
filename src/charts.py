import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
import sys
sys.path.append(os.path.dirname(__file__))
from load_data import load_rows
from analysis import count_by_age_band, count_by_year, get_age, get_engine


def main():
    records = load_rows()
    os.makedirs("charts", exist_ok=True)

    years = count_by_year(records)
    bands = count_by_age_band(records)

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(list(years.keys()), list(years.values()))
    ax.set_title("Количество ДТП по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Количество ДТП")
    fig.savefig("charts/by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(list(bands.keys()), list(bands.values()))
    ax.set_title("Количество ДТП по возрастным группам")
    ax.set_xlabel("Возрастная группа")
    ax.set_ylabel("Количество ДТП")
    ax.set_ylim(bottom=0)
    fig.savefig("charts/by_age_band.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    ages = []
    for r in records:
        a = get_age(r)
        if a is not None and a > 0:
            ages.append(a)

    fig, ax = plt.subplots()
    ax.hist(ages, bins=20)
    ax.set_title("Распределение возраста водителей")
    ax.set_xlabel("Возраст")
    ax.set_ylabel("Количество")
    fig.savefig("charts/age_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    xs = []
    ys = []
    for r in records:
        a = get_age(r)
        c = get_engine(r)
        if a is not None and c is not None and a > 0 and c > 0:
            xs.append(a)
            ys.append(c)

    fig, ax = plt.subplots()
    ax.scatter(xs[:500], ys[:500], s=5, alpha=0.5)
    ax.set_title("Возраст водителя и объём двигателя")
    ax.set_xlabel("Возраст")
    ax.set_ylabel("Объём двигателя, куб. см")
    fig.savefig("charts/age_engine.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main() 