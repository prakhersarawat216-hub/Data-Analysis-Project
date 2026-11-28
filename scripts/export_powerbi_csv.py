import sqlite3
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "sql" / "sqlite" / "movie_analysis.db"
OUTPUT = ROOT / "powerbi"

TABLES = [
    "dim_movie",
    "dim_date",
    "dim_genre",
    "dim_director",
    "dim_production_company",
    "dim_country",
    "fact_movie_performance",
]


def main():
    if not DB.exists():
        raise FileNotFoundError(DB)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB)
    for table in TABLES:
        frame = pd.read_sql_query(f"SELECT * FROM {table}", connection)
        frame.to_csv(OUTPUT / f"{table}.csv", index=False)
    connection.close()
    print(f"Exported {len(TABLES)} Power BI CSV files to {OUTPUT}")


if __name__ == "__main__":
    main()
