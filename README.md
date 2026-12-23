# Анализ ДТП в России (dtp201804-1.csv)

**Автор:** Крупинова Кристина (группа ММ-7)  
**Источник данных:** source.csv (статистика ДТП в России за апрель–декабрь 2018, 39 086 записей)  
**Исследовательский вопрос:** В каких регионах России больше всего ДТП и как количество ДТП меняется по месяцам?

## Структура проекта

```text
data-sc101-project/
├── README.md
├── report.md
├── data/
│   └── source.csv
├── src/
│   ├── load_data.py
│   ├── analysis.py
│   └── charts.py
├── results/
│   └── answers.txt
├── charts/
│   ├── line_monthly.png
│   ├── bar_top_regions.png
│   ├── hist_accidents.png
│   └── scatter_fatalities.png
└── dashboard/
    ├── LINK.txt
    └── dashboard.png
