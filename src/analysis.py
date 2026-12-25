import csv                          # Импортируем модуль для чтения CSV-файлов
import numpy as np                  # Импортируем NumPy для работы с массивами
from collections import defaultdict # Импортируем defaultdict — словарь со значением по умолчанию

def load_rows(path="data/source.csv"):  # Функция загрузки строк из CSV
    rows = []                           # Создаём пустой список для строк
    with open(path, "r", encoding="utf-8") as f:  # Открываем файл в режиме чтения с кодировкой UTF-8
        reader = csv.DictReader(f)      # Создаём читатель, который делает из каждой строки словарь
        for row in reader:              # Перебираем все строки файла
            rows.append(row)            # Добавляем каждую строку (словарь) в список
    return rows                         # Возвращаем список строк

def count_rows(rows):                   # Функция подсчёта количества строк
    return len(rows)                    # Возвращаем длину списка

def top_category(rows, cat_col):        # Функция поиска самой частой категории
    data = defaultdict(int)             # Создаём словарь, где по умолчанию значение 0
    for r in rows:                      # Перебираем строки
        data[r[cat_col]] += 1           # Увеличиваем счётчик для категории на 1
    return max(data, key=data.get)      # Возвращаем ключ с максимальным значением

def count_by_year(rows):                # Функция подсчёта количества по годам
    result = defaultdict(int)           # Словарь для счётчиков по годам
    for r in rows:                      # Перебираем строки
        accident_id = r.get("\ufeffAccident_Index") or r.get("Accident_Index") or ""  # Берём ID аварии (с учётом BOM)
        year = accident_id[:4]          # Первые 4 символа — это год
        if year.isdigit():              # Проверяем, что год состоит из цифр
            result[year] += 1           # Увеличиваем счётчик для этого года
    return dict(result)                 # Возвращаем обычный словарь

def filter_motorcycles(rows):           # Функция фильтрации строк с мотоциклами
    moto_codes = {"2", "3", "4", "5"}   # Коды мотоциклов и мопедов в STATS19
    return [r for r in rows if r.get("Vehicle_Type") in moto_codes]  # Оставляем только мотоциклы

def avg_engine_capacity(rows):          # Функция среднего объёма двигателя
    vals = []                           # Список для подходящих значений
    for r in rows:                      # Перебираем строки
        try:                            # Пытаемся преобразовать значение
            v = float(r["Engine_Capacity_(CC)"])  # Берём объём двигателя
            if v > 0:                   # Отбрасываем нулевые и отрицательные
                vals.append(v)          # Добавляем значение в список
        except:                         # Если ошибка преобразования
            pass                        # Пропускаем строку
    return sum(vals) / len(vals) if vals else 0  # Возвращаем среднее или 0

def avg_age_moto_drivers(moto_rows):    # Функция среднего возраста водителей мотоциклов
    vals = []                           # Список возрастов
    for r in moto_rows:                 # Перебираем строки с мотоциклами
        try:                            # Пытаемся преобразовать
            v = float(r["Age_of_Driver"])  # Берём возраст водителя
            if 15 <= v <= 100:          # Оставляем реалистичные возрасты
                vals.append(v)          # Добавляем в список
        except:                         # Если ошибка
            pass                        # Пропускаем
    return sum(vals) / len(vals) if vals else 0  # Возвращаем среднее или 0

def compare_two_categories(rows, cat_col, v1, v2):  # Функция сравнения двух категорий
    d = defaultdict(int)                # Словарь счётчиков
    for r in rows:                      # Перебираем строки
        c = r[cat_col]                  # Берём категорию строки
        if c in (v1, v2):               # Если это одна из двух категорий
            d[c] += 1                   # Увеличиваем счётчик
    return d.get(v1, 0), d.get(v2, 0)   # Возвращаем два числа

if __name__ == "__main__":              # Блок, который выполняется только при запуске файла
    rows = load_rows()                  # Загружаем все строки из CSV
    moto = filter_motorcycles(rows)     # Фильтруем только мотоциклы
    years = count_by_year(rows)         # Считаем количество по годам

    lines = []                          # Список для строк отчёта
    lines.append(f"Строк в файле: {count_rows(rows)}")  # Добавляем количество строк
    lines.append(f"Средний объём двигателя (CC): {avg_engine_capacity(rows):.1f}")  # Добавляем средний объём двигателя
    lines.append(f"Топ тип транспорта по количеству: {top_category(rows, 'Vehicle_Type')}")  # Добавляем самую частую категорию
    lines.append(f"По годам: {years}")  # Добавляем распределение по годам
    c1, c2 = compare_two_categories(rows, "Vehicle_Type", "2", "9")  # Сравниваем тип 2 (мопед) и 9 (легковой)
    lines.append(f"Сравнение типов транспорта (2 vs 9): {c1} vs {c2}")  # Добавляем сравнение
    lines.append(f"Строк с мотоциклами: {len(moto)}")  # Добавляем количество мотоциклов
    lines.append(f"Доля мотоциклов: {len(moto)/len(rows)*100:.2f}%")  # Добавляем долю мотоциклов
    lines.append(f"Средний возраст водителя мотоцикла: {avg_age_moto_drivers(moto):.1f} лет")  # Добавляем средний возраст водителя мотоцикла

    text = "\n".join(lines)             # Склеиваем строки через перенос
    print(text)                         # Печатаем текст в терминал
    with open("results/answers.txt", "w", encoding="utf-8") as f:  # Открываем файл для записи
        f.write(text)                   # Записываем текст в файл

    # === NumPy блок ===
    print("\n--- NumPy ---")            # Печатаем заголовок
    ages = np.array([float(r["Age_of_Driver"]) for r in rows if r["Age_of_Driver"].replace('.','',1).isdigit() and float(r["Age_of_Driver"]) > 0])  # Массив возрастов (только положительные числа)
    print("Форма массива возрастов:", ages.shape)  # Выводим форму массива (сколько элементов)
    print("Средний возраст:", ages.mean())          # Выводим средний возраст
    print("Максимальный возраст:", ages.max())      # Выводим максимальный возраст
    above = ages[ages > ages.mean()]                # Отбираем возрасты выше среднего (маска)
    print("Водителей старше среднего:", len(above)) # Выводим количество таких водителей

    table = np.array([[float(r["Age_of_Driver"]), float(r["Engine_Capacity_(CC)"])] for r in rows  # Таблица из двух столбцов: возраст и объём двигателя
                      if r["Age_of_Driver"].replace('.','',1).isdigit() and float(r["Age_of_Driver"]) > 0  # Возраст — положительное число
                      and r["Engine_Capacity_(CC)"].replace('.','',1).isdigit() and float(r["Engine_Capacity_(CC)"]) > 0])  # Объём двигателя — положительное число
    print("Форма таблицы (возраст, объём):", table.shape)  # Выводим форму таблицы
    print("Первые 3 строки, 2 столбца:\n", table[:3, :2])  # Выводим срез: первые 3 строки и 2 столбца 