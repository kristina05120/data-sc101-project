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

def main():
    data = load_csv("data/source.csv")
    print(f"Прочитано строк: {count_rows(data)}")
    print(f"Среднее количество ДТП в месяц: {avg_accidents_per_month(data):.1f}")
    print(f"Регион с наибольшим количеством ДТП: {top_region(data)}")
    print("Количество ДТП по месяцам:")
    for m, c in accidents_by_month(data).items():
        print(f"  {m} месяц: {c}")

if __name__ == "__main__":
    main()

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