# Проект: анализ ДТП с участием мотоциклов

Автор: Подоляк Анна 

## Исследовательский вопрос
Водители какого возраста и с каким объёмом двигателя чаще всего попадают в ДТП, и в какие годы это происходило чаще?

## Использованные данные
Открытый CSV-файл с данными о ДТП (Kaggle, `Vehicles0515`).
Из-за большого размера (194 МБ) файл `source.csv` приложен в разделе **Releases** репозитория.
Основные колонки: `Accident_Index`, `Vehicle_Type`, `Age_of_Driver`, `Age_Band_of_Driver`, `Sex_of_Driver`, `Engine_Capacity_(CC)`. Дашборд лежит в Dashboard/LINK.txt 

## Структура проекта
- `data/source.csv` — исходные данные (скачать из Releases и положить сюда)
- `src/load_data.py` — чтение CSV вручную
- `src/analysis.py` — функции анализа и запись `results/answers.txt`
- `src/numpy_block.py` — NumPy: маска, среднее, максимум, срез таблицы
- `src/charts.py` — построение четырёх графиков Matplotlib
- `results/answers.txt` — текстовый отчёт с основными числами
- `charts/` — четыре графика
- `dashboard/` — ссылка на дашборд DataLens и скриншот
- `report.md` — выводы и ограничение данных

## Как запустить
1. Скачать `source.csv` из раздела Releases и положить в `data/`.
2. Установить зависимости:
   ```bash
   pip install numpy matplotlib 