from __future__ import annotations

from pathlib import Path
import shutil
import textwrap

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
VIZ_DIR = BASE_DIR / "visualizations"

POLICE_FILE = BASE_DIR / "police_deaths_USA_v7.csv"
K9_FILE = BASE_DIR / "k9_deaths_USA_v7.csv"


def ensure_dirs() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    VIZ_DIR.mkdir(parents=True, exist_ok=True)


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    if not POLICE_FILE.exists() or not K9_FILE.exists():
        raise FileNotFoundError("Source CSV files were not found in NEW_PROJECT root.")

    # Keep raw copies in data/raw for repository structure requirements.
    shutil.copy2(POLICE_FILE, RAW_DIR / POLICE_FILE.name)
    shutil.copy2(K9_FILE, RAW_DIR / K9_FILE.name)

    police = pd.read_csv(POLICE_FILE)
    k9 = pd.read_csv(K9_FILE)
    return police, k9


def prepare_data(police_raw: pd.DataFrame, k9_raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    police = police_raw.copy()
    k9 = k9_raw.copy()

    police = police.drop_duplicates()
    k9 = k9.drop_duplicates()

    for df in [police, k9]:
        df["End_Of_Watch"] = pd.to_datetime(df["End_Of_Watch"], errors="coerce")
        df["year"] = df["End_Of_Watch"].dt.year
        df["Cause"] = df["Cause"].fillna("Unknown").astype(str).str.strip()
        df["State"] = df["State"].fillna("Unknown").astype(str).str.strip()
        df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    police = police.dropna(subset=["year"]).copy()
    k9 = k9.dropna(subset=["year"]).copy()
    police["year"] = police["year"].astype(int)
    k9["year"] = k9["year"].astype(int)

    police["record_type"] = "Officer"
    k9["record_type"] = "K9"
    return police, k9


def create_summary_tables(police: pd.DataFrame, k9: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    annual = pd.DataFrame(
        {
            "year": sorted(set(police["year"]).union(set(k9["year"]))),
        }
    )
    annual["officer_deaths"] = annual["year"].map(police.groupby("year").size()).fillna(0).astype(int)
    annual["k9_deaths"] = annual["year"].map(k9.groupby("year").size()).fillna(0).astype(int)

    top10_states = (
        police[~police["State"].isin(["United States", "US", "Unknown"])]
        .groupby("State", as_index=False)
        .size()
        .rename(columns={"size": "officer_deaths"})
        .sort_values("officer_deaths", ascending=False)
        .head(10)
        .reset_index(drop=True)
    )

    causes = (
        police.groupby("Cause", as_index=False)
        .size()
        .rename(columns={"size": "officer_deaths"})
        .sort_values("officer_deaths", ascending=False)
        .head(12)
        .reset_index(drop=True)
    )
    return annual, top10_states, causes


def create_visualizations(
    police: pd.DataFrame, k9: pd.DataFrame, annual: pd.DataFrame, top10_states: pd.DataFrame, causes: pd.DataFrame
) -> None:
    plt.style.use("ggplot")

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.plot(annual["year"], annual["officer_deaths"], linewidth=2, label="Officer deaths")
    ax.plot(annual["year"], annual["k9_deaths"], linewidth=2, label="K9 deaths")
    ax.set_title("Annual line-of-duty deaths in the USA")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of deaths")
    ax.legend()
    fig.tight_layout()
    fig.savefig(VIZ_DIR / "01_annual_deaths_trend.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 6))
    bars = causes.copy()
    ax.barh(bars["Cause"][::-1], bars["officer_deaths"][::-1], color="#2a9d8f")
    ax.set_title("Top causes of officer deaths (all years)")
    ax.set_xlabel("Number of deaths")
    ax.set_ylabel("Cause")
    fig.tight_layout()
    fig.savefig(VIZ_DIR / "02_top_causes_officer_deaths.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 6))
    ax.barh(top10_states["State"][::-1], top10_states["officer_deaths"][::-1], color="#457b9d")
    ax.set_title("Top-10 states by officer deaths")
    ax.set_xlabel("Number of deaths")
    ax.set_ylabel("State")
    fig.tight_layout()
    fig.savefig(VIZ_DIR / "03_top_states_officer_deaths.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    officer_age = police["Age"].dropna()
    k9_age = k9["Age"].dropna()
    ax.hist(officer_age, bins=25, alpha=0.65, label="Officers")
    ax.hist(k9_age, bins=20, alpha=0.65, label="K9")
    ax.set_title("Age distribution at end of watch")
    ax.set_xlabel("Age")
    ax.set_ylabel("Count")
    ax.legend()
    fig.tight_layout()
    fig.savefig(VIZ_DIR / "04_age_distribution_officer_k9.png", dpi=150)
    plt.close(fig)


def export_methodology(police: pd.DataFrame, k9: pd.DataFrame) -> None:
    min_year = min(police["year"].min(), k9["year"].min())
    max_year = max(police["year"].max(), k9["year"].max())
    text = textwrap.dedent(
        f"""
        # Методология обработки данных

        - Источник данных: набор данных Kaggle "Police Deaths in USA from 1791 to 2022".
        - Использованы два файла: police_deaths_USA_v7.csv и k9_deaths_USA_v7.csv.
        - Формат сырых данных: одна строка = один случай гибели в исполнении служебных обязанностей.
        - Период анализа в данных после парсинга дат: {min_year}-{max_year}.
        - Очистка:
          - удалены полные дубликаты;
          - поле End_Of_Watch приведено к типу datetime;
          - извлечен признак year для временного анализа;
          - категории Cause и State нормализованы;
          - Age приведен к числовому формату.
        - Пропуски сохранены как NaN и не заполнялись искусственно.
        """
    ).strip()
    (BASE_DIR / "data" / "METHODOLOGY.md").write_text(text, encoding="utf-8")


def export_codebook() -> None:
    codebook = pd.DataFrame(
        [
            ["Rank", "Звание сотрудника / служебная категория K9", "Kaggle police deaths dataset"],
            ["Name", "Имя погибшего сотрудника или K9", "Kaggle police deaths dataset"],
            ["Age", "Возраст на момент гибели", "Kaggle police deaths dataset"],
            ["End_Of_Watch", "Дата гибели", "Kaggle police deaths dataset"],
            ["Cause", "Причина гибели", "Kaggle police deaths dataset"],
            ["Department", "Подразделение", "Kaggle police deaths dataset"],
            ["State", "Штат / география", "Kaggle police deaths dataset"],
            ["year", "Год, выделенный из End_Of_Watch", "Расчет автора проекта"],
            ["record_type", "Тип записи: Officer или K9", "Расчет автора проекта"],
        ],
        columns=["field", "description", "source"],
    )
    codebook.to_csv(CLEAN_DIR / "codebook.csv", index=False)


def main() -> None:
    ensure_dirs()
    police_raw, k9_raw = load_data()
    police, k9 = prepare_data(police_raw, k9_raw)
    annual, top10_states, causes = create_summary_tables(police, k9)

    police.to_csv(CLEAN_DIR / "police_deaths_cleaned.csv", index=False)
    k9.to_csv(CLEAN_DIR / "k9_deaths_cleaned.csv", index=False)
    annual.to_csv(CLEAN_DIR / "annual_officer_k9_deaths.csv", index=False)
    top10_states.to_csv(CLEAN_DIR / "top10_states_officer_deaths.csv", index=False)
    causes.to_csv(CLEAN_DIR / "top_causes_officer_deaths.csv", index=False)

    export_codebook()
    export_methodology(police, k9)
    create_visualizations(police, k9, annual, top10_states, causes)


if __name__ == "__main__":
    main()
