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