import csv
import os

def load_csv(filepath=None):
    if filepath is None:
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        filepath = os.path.join(base, "data", "source.csv")
    rows = []
    with open(filepath, 'r', encoding='cp1251') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    data = load_csv()
    print(f"Прочитано строк: {len(data)}")
    print(f"Поля: {list(data[0].keys())}")