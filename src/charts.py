import os
import matplotlib.pyplot as plt
from load_data import load_csv
from analysis import accidents_by_month

data = load_csv()

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

monthly = accidents_by_month(data)
months = list(monthly.keys())
counts = list(monthly.values())
fig, ax = plt.subplots()
ax.plot(months, counts, marker='o')
ax.set_title("Изменение количества ДТП по месяцам")
ax.set_xlabel("Месяц")
ax.set_ylabel("Количество ДТП")
fig.savefig(os.path.join(base, "charts", "line_monthly.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

region_counts = {}
for row in data:
    r = row['reg_name']
    region_counts[r] = region_counts.get(r, 0) + 1
top10 = sorted(region_counts.items(), key=lambda x: x[1], reverse=True)[:10]
names = [x[0] for x in top10]
values = [x[1] for x in top10]
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(names, values)
ax.set_title("Топ-10 регионов по количеству ДТП")
ax.set_xlabel("Количество ДТП")
ax.set_ylabel("Регион")
ax.set_xlim(left=0)
fig.savefig(os.path.join(base, "charts", "bar_top_regions.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

all_counts = list(region_counts.values())
fig, ax = plt.subplots()
ax.hist(all_counts, bins=20)
ax.set_title("Распределение количества ДТП по регионам")
ax.set_xlabel("Количество ДТП")
ax.set_ylabel("Количество регионов")
fig.savefig(os.path.join(base, "charts", "hist_accidents.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

fatal_by_region = {}
for row in data:
    r = row['reg_name']
    if row['fatalities_amount']:
        fatal_by_region[r] = fatal_by_region.get(r, 0) + int(row['fatalities_amount'])
regions = list(region_counts.keys())
x = [region_counts[r] for r in regions]
y = [fatal_by_region.get(r, 0) for r in regions]
fig, ax = plt.subplots()
ax.scatter(x, y, alpha=0.5)
ax.set_title("Связь количества ДТП и числа погибших (по регионам)")
ax.set_xlabel("Количество ДТП")
ax.set_ylabel("Число погибших")
fig.savefig(os.path.join(base, "charts", "scatter_fatalities.png"), dpi=160, bbox_inches="tight")
plt.close(fig)

print("Графики сохранены в charts/")