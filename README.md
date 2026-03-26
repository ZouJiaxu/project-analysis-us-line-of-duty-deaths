# Итоговый проект: Гибель сотрудников полиции и K9 в США

## Синопсис
Проект представляет собой исследование случаев гибели сотрудников правоохранительных органов и служебных собак K9 в США на историческом горизонте данных. В работе реализован полный аналитический цикл: очистка исходных таблиц, стандартизация полей, расчет ключевых сводных показателей, визуализация и публикация результатов в репозитории.

Основа исследования — сравнение временной динамики, причин гибели и географического распределения случаев.

## Актуальность
Тема профессиональных рисков в правоохранительной деятельности важна для анализа безопасности, профилактики инцидентов и планирования мер защиты персонала. Исторические данные позволяют выделить устойчивые закономерности по причинам, периодам и территориям.

## Исследовательские вопросы
1. Как менялась ежегодная динамика смертей сотрудников и K9 во времени?
2. Какие причины являются наиболее частыми среди гибели сотрудников?
3. Какие штаты имеют наибольшее количество зарегистрированных случаев?
4. Как выглядит распределение возраста погибших сотрудников и K9?

## Данные
- Источник: Kaggle dataset  
  [Police Deaths in USA from 1791 to 2022](https://www.kaggle.com/datasets/mayureshkoli/police-deaths-in-usa-from-1791-to-2022)
- Использованные файлы:
  - `police_deaths_USA_v7.csv`
  - `k9_deaths_USA_v7.csv`
- Очищенные таблицы:
  - `data/cleaned/police_deaths_cleaned.csv`
  - `data/cleaned/k9_deaths_cleaned.csv`
  - `data/cleaned/annual_officer_k9_deaths.csv`
  - `data/cleaned/top10_states_officer_deaths.csv`
  - `data/cleaned/top_causes_officer_deaths.csv`
  - `data/cleaned/codebook.csv`
- Методология обработки: `data/METHODOLOGY.md`

### Сбор и очистка
- Удалены полные дубликаты в обоих датасетах.
- Поле `End_Of_Watch` приведено к формату даты, извлечен признак `year`.
- Поля `Cause` и `State` нормализованы (обработка пустых значений и пробелов).
- Поле `Age` приведено к числовому формату.
- Пропуски оставлены как `NaN` без искусственного заполнения.

## Анализ
Выполнены:
- динамика числа случаев по годам для сотрудников и K9;
- топ причин гибели сотрудников за весь период;
- топ-10 штатов по числу зарегистрированных случаев;
- сравнение возрастных распределений сотрудников и K9.

Ключевые выводы:
- Для сотрудников заметно более высокое количество случаев по сравнению с K9 на всем горизонте данных.
- Наибольший вклад среди причин гибели сотрудников дает `Gunfire`.
- В числе штатов с максимальными значениями находятся Texas, New York и California.
- Возрастные распределения сотрудников и K9 отличаются по форме и диапазону, что важно учитывать в интерпретации рисков.

## Визуализации
1. Годовая динамика погибших сотрудников и K9: `visualizations/01_annual_deaths_trend.png`  
2. Топ причин гибели сотрудников: `visualizations/02_top_causes_officer_deaths.png`  
3. Топ-10 штатов по числу погибших сотрудников: `visualizations/03_top_states_officer_deaths.png`  
4. Распределение возраста погибших сотрудников и K9: `visualizations/04_age_distribution_officer_k9.png`

![Годовая динамика](visualizations/01_annual_deaths_trend.png)
![Топ причин гибели](visualizations/02_top_causes_officer_deaths.png)
![Топ штатов](visualizations/03_top_states_officer_deaths.png)
![Распределение возраста](visualizations/04_age_distribution_officer_k9.png)

## Референсы
- [Kaggle: Police Deaths in USA from 1791 to 2022](https://www.kaggle.com/datasets/mayureshkoli/police-deaths-in-usa-from-1791-to-2022)
- [Пример оформления исследовательского репозитория](https://github.com/owid/co2-data)

## Инструменты
- Python (`pandas`, `matplotlib`)
- Jupyter Notebook (`final_scrapper_program_with_comments.ipynb`, `correction.ipynb`)
- GitHub
- Markdown (`README.md`)

## Структура репозитория
```text
NEW_PROJECT/
├── police_deaths_USA_v7.csv
├── k9_deaths_USA_v7.csv
├── final_scrapper_program_with_comments.ipynb
├── correction.ipynb
├── data/
│   ├── cleaned/
│   │   ├── police_deaths_cleaned.csv
│   │   ├── k9_deaths_cleaned.csv
│   │   ├── annual_officer_k9_deaths.csv
│   │   ├── top10_states_officer_deaths.csv
│   │   ├── top_causes_officer_deaths.csv
│   │   └── codebook.csv
│   └── METHODOLOGY.md
├── visualizations/
│   ├── 01_annual_deaths_trend.png
│   ├── 02_top_causes_officer_deaths.png
│   ├── 03_top_states_officer_deaths.png
│   └── 04_age_distribution_officer_k9.png
├── scripts/
│   └── build_project.py
└── README.md
```

## Как воспроизвести
1. Перейти в папку `NEW_PROJECT`.
2. Выполнить:
   ```bash
   python scripts/build_project.py
   ```
3. Проверить результаты в `data/cleaned/` и `visualizations/`.
