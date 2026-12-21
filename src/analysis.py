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

if __name__ == "__main__":
    main()