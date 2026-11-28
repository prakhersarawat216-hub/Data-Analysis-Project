import sqlite3
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "synthetic" / "synthetic_movies_raw.csv"
CLEANED = ROOT / "data" / "processed" / "synthetic_movies_cleaned.csv"
DB = ROOT / "sql" / "sqlite" / "movie_analysis.db"


def test_dataset_loads_successfully():
    frame = pd.read_csv(RAW)
    assert len(frame) == 10250
    assert "movie_id" in frame.columns


def test_movie_ids_are_valid():
    frame = pd.read_csv(CLEANED)
    assert frame["movie_id"].notna().all()
    assert frame["movie_id"].str.startswith("SYN-").all()


def test_duplicate_records_are_detected():
    raw = pd.read_csv(RAW)
    assert raw["movie_id"].duplicated().sum() == 250


def test_ratings_stay_between_zero_and_ten():
    frame = pd.read_csv(CLEANED)
    ratings = frame["imdb_rating"].dropna()
    assert ratings.between(0, 10).all()


def test_budget_values_are_valid():
    frame = pd.read_csv(CLEANED)
    budgets = frame["budget"].dropna()
    assert (budgets > 0).all()


def test_revenue_values_are_valid():
    frame = pd.read_csv(CLEANED)
    for column in ["domestic_revenue", "international_revenue", "worldwide_revenue"]:
        values = frame[column].dropna()
        assert (values >= 0).all()


def test_release_dates_are_valid():
    frame = pd.read_csv(CLEANED)
    dates = frame["release_date"].dropna()
    parsed = pd.to_datetime(dates, format="%Y-%m-%d", errors="coerce")
    assert parsed.notna().all()


def test_worldwide_revenue_reconciliation_status_exists():
    frame = pd.read_csv(CLEANED)
    assert "revenue_reconciliation" in frame.columns
    assert set(frame["revenue_reconciliation"]).issuperset({"MATCH", "MISMATCH", "NOT_CHECKABLE"})


def test_foreign_key_relationships_are_valid():
    connection = sqlite3.connect(DB)
    fact_count = connection.execute("SELECT COUNT(*) FROM fact_movie_performance").fetchone()[0]
    for table, key in [
        ("dim_movie", "movie_key"),
        ("dim_date", "date_key"),
        ("dim_genre", "genre_key"),
        ("dim_director", "director_key"),
        ("dim_production_company", "company_key"),
        ("dim_country", "country_key"),
    ]:
        orphan_count = connection.execute(
            f"""
            SELECT COUNT(*)
            FROM fact_movie_performance f
            LEFT JOIN {table} d ON d.{key} = f.{key}
            WHERE d.{key} IS NULL
            """
        ).fetchone()[0]
        assert orphan_count == 0
    connection.close()
    assert fact_count == 10000


def test_python_and_sql_kpi_totals_reconcile():
    python_frame = pd.read_csv(CLEANED)
    python_total = python_frame["worldwide_revenue"].sum()
    connection = sqlite3.connect(DB)
    sql_total = connection.execute(
        "SELECT SUM(worldwide_revenue) FROM fact_movie_performance"
    ).fetchone()[0]
    connection.close()
    assert abs(python_total - sql_total) < 0.01


def test_roi_is_not_calculated_for_invalid_budgets():
    frame = pd.read_csv(CLEANED)
    invalid = frame["budget"].isna() | (pd.to_numeric(frame["budget"], errors="coerce") <= 0)
    assert frame.loc[invalid, "roi_pct"].isna().all()


def test_missing_value_rules_are_applied():
    frame = pd.read_csv(CLEANED)
    assert frame["imdb_rating"].isna().sum() >= 1
    assert frame["budget"].isna().sum() >= 1
    assert frame["release_date"].isna().sum() >= 1
