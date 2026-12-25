import os
import sys
sys.path.append(os.path.dirname(__file__))
from load_data import load_rows


def get_age(record):
    try:
        return int(record.get("Age_of_Driver", ""))
    except ValueError:
        return None


def get_engine(record):
    try:
        return float(record.get("Engine_Capacity_(CC)", ""))
    except ValueError:
        return None


def valid_records(records):
    result = []
    for r in records:
        age = get_age(r)
        if age is not None and age > 0:
            result.append(r)
    return result


def average_age(records):
    ages = []
    for r in records:
        a = get_age(r)
        if a is not None and a > 0:
            ages.append(a)
    if not ages:
        return 0
    return sum(ages) / len(ages)


def count_by_age_band(records):
    counts = {}
    for r in records:
        band = r.get("Age_Band_of_Driver", "")
        if band:
            counts[band] = counts.get(band, 0) + 1
    return counts


def count_by_year(records):
    counts = {}
    for r in records:
        idx = r.get("Accident_Index", "")
        year = ""
        for i in range(len(idx) - 3):
            part = idx[i:i + 4]
            if part.isdigit():
                year = part
                break
        if year:
            counts[year] = counts.get(year, 0) + 1
    return counts


def count_by_sex(records):
    counts = {}
    for r in records:
        sex = r.get("Sex_of_Driver", "")
        if sex:
            counts[sex] = counts.get(sex, 0) + 1
    return counts


def average_engine_capacity(records):
    caps = []
    for r in records:
        c = get_engine(r)
        if c is not None and c > 0:
            caps.append(c)
    if not caps:
        return 0
    return sum(caps) / len(caps)


def top_key(counts):
    best = ""
    best_count = -1
    for key in counts:
        if counts[key] > best_count:
            best_count = counts[key]
            best = key
    return best, best_count


def main():
    records = load_rows()
    valid = valid_records(records)

    age_avg = average_age(valid)
    age_bands = count_by_age_band(valid)
    years = count_by_year(valid)
    sexes = count_by_sex(valid)
    eng_avg = average_engine_capacity(valid)

    top_band, top_band_count = top_key(age_bands)

    if years:
        first_year = min(years)
        last_year = max(years)
        total_years = sum(years.values())
    else:
        first_year = "-"
        last_year = "-"
        total_years = 0

    lines = [
        f"Строк прочитано: {len(records)}",
        f"Средний возраст водителя: {age_avg:.1f}",
        f"Самая частая возрастная группа: {top_band} ({top_band_count})",
        f"Количество ДТП по годам: {first_year}–{last_year} (всего {total_years})",
        f"Мужчины / женщины: {sexes.get('1', 0)} / {sexes.get('2', 0)}",
        f"Средний объём двигателя: {eng_avg:.0f} куб. см",
    ]

    text = "\n".join(lines)
    print(text)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main() 