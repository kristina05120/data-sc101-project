import os
import numpy as np
from load_data import load_csv


def count_rows(data):
    """1. Количество прочитанных строк"""
    return len(data)


def avg_accidents_per_month(data):
    """2. Среднее количество ДТП в месяц"""
    months = {}
    for row in data:
        m = row['crash_date'][4:6]
        months[m] = months.get(m, 0) + 1
    return sum(months.values()) / len(months)


def top_region(data):
    """3. Регион с наибольшим количеством ДТП"""
    counts = {}
    for row in data:
        r = row['reg_name']
        counts[r] = counts.get(r, 0) + 1
    return max(counts, key=counts.get)


def accidents_by_month(data):
    """4. Количество ДТП по месяцам"""
    months = {}
    for row in data:
        m = row['crash_date'][4:6]
        months[m] = months.get(m, 0) + 1
    return dict(sorted(months.items()))


def compare_two_regions(data, r1, r2):
    """5. Сравнение двух регионов"""
    c1 = sum(1 for row in data if row['reg_name'] == r1)
    c2 = sum(1 for row in data if row['reg_name'] == r2)
    return {r1: c1, r2: c2}


def fatalities_per_accident(data):
    """6. Среднее число погибших на одно ДТП"""
    total_fatal = sum(int(row['fatalities_amount']) for row in data if row['fatalities_amount'])
    return total_fatal / len(data) if data else 0


def numpy_block(data):
    """Блок NumPy"""
    fatal = np.array([int(row['fatalities_amount']) for row in data if row['fatalities_amount']])
    print("Форма массива погибших:", fatal.shape)
    print("Среднее:", fatal.mean(), "Максимум:", fatal.max())
    above = fatal[fatal > fatal.mean()]
    print("Количество значений выше среднего:", len(above))

    pairs = np.array([[int(row['fatalities_amount']), int(row['victims_amount'])]
                      for row in data
                      if row['fatalities_amount'] and row['victims_amount']])
    print("Форма двумерной таблицы:", pairs.shape)
    print("Первые 3 строки, первые 2 столбца:\n", pairs[:3, :2])


def main():
    data = load_csv()
    results = []
    results.append(f"Прочитано строк: {count_rows(data)}")
    results.append(f"Среднее количество ДТП в месяц: {avg_accidents_per_month(data):.1f}")
    results.append(f"Регион с наибольшим количеством ДТП: {top_region(data)}")
    results.append("Количество ДТП по месяцам:")
    for m, c in accidents_by_month(data).items():
        results.append(f"  {m} месяц: {c}")
    results.append("Сравнение двух регионов:")
    for r, c in compare_two_regions(data, "Московская область", "г. Москва").items():
        results.append(f"  {r}: {c}")
    results.append(f"Среднее число погибших на одно ДТП: {fatalities_per_accident(data):.3f}")

    output = "\n".join(results)
    print(output)

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    results_path = os.path.join(base, "results", "answers.txt")
    with open(results_path, "w", encoding="utf-8") as f:
        f.write(output + "\n")

    print("\n--- Блок NumPy ---")
    numpy_block(data)


if __name__ == "__main__":
    main()