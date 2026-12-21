import csv

def load_csv(filepath):
    """Читает CSV-файл, возвращает список словарей"""
    rows = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    data = load_csv("data/source.csv")
    print(f"Прочитано строк: {len(data)}")
    print(f"Поля: {list(data[0].keys())}")