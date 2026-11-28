from pathlib import Path
import sqlite3

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "processed" / "synthetic_movies_cleaned.csv"
DB = ROOT / "sql" / "sqlite" / "movie_analysis.db"


def insert_dimension(connection, table, key, name_column, values):
    mapping = {}
    for value in sorted(set(values.dropna().astype(str).str.strip())):
        if not value:
            continue
        cursor = connection.execute(
            f"INSERT INTO {table} ({name_column}) VALUES (?)",
            (value,),
        )
        mapping[value] = cursor.lastrowid
    return mapping


def main():
    if not CSV.exists():
        raise FileNotFoundError(CSV)

    frame = pd.read_csv(CSV, keep_default_na=False)
    connection = sqlite3.connect(DB)
    connection.execute("PRAGMA foreign_keys = ON")

    for table in [
        "fact_movie_performance",
        "dim_movie",
        "dim_date",
        "dim_genre",
        "dim_director",
        "dim_production_company",
        "dim_country",
    ]:
        connection.execute(f"DELETE FROM {table}")

    movie_mapping = {}
    for movie_id in frame["movie_id"].drop_duplicates():
        row = frame.loc[frame["movie_id"] == movie_id].iloc[0]
        cursor = connection.execute(
            """
            INSERT INTO dim_movie
            (movie_id, title, language, certification, runtime_minutes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                movie_id,
                row["title"],
                row["language"] or None,
                row["certification"] or None,
                int(row["runtime_minutes"]) if str(row["runtime_minutes"]).isdigit() else None,
            ),
        )
        movie_mapping[movie_id] = cursor.lastrowid

    date_mapping = {(None, None, None): 1}
    connection.execute(
        "INSERT OR IGNORE INTO dim_date (date_key, full_date, release_year, release_month, release_day) "
        "VALUES (?, ?, ?, ?, ?)",
        (1, None, 1900, None, None),
    )
    for _, row in frame.iterrows():
        date_text = str(row["release_date"]).strip()
        year = str(row["release_year"]).strip()
        if date_text:
            parts = date_text.split("-")
            if len(parts) == 3:
                release_year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
                key = (release_year, month, day)
                if key not in date_mapping:
                    cursor = connection.execute(
                        "INSERT INTO dim_date (full_date, release_year, release_month, release_day) "
                        "VALUES (?, ?, ?, ?)",
                        (date_text, release_year, month, day),
                    )
                    date_mapping[key] = cursor.lastrowid
        elif year.isdigit():
            key = (int(year), None, None)
            if key not in date_mapping:
                cursor = connection.execute(
                    "INSERT INTO dim_date (full_date, release_year, release_month, release_day) "
                    "VALUES (?, ?, ?, ?)",
                    (None, int(year), None, None),
                )
                date_mapping[key] = cursor.lastrowid

    genre_mapping = insert_dimension(connection, "dim_genre", "genre_key", "genre_name", frame["genre"])
    director_mapping = insert_dimension(connection, "dim_director", "director_key", "director_name", frame["director"])
    company_mapping = insert_dimension(connection, "dim_production_company", "company_key", "company_name", frame["production_company"])
    country_mapping = insert_dimension(connection, "dim_country", "country_key", "country_name", frame["country"])

    for _, row in frame.iterrows():
        date_text = str(row["release_date"]).strip()
        year = str(row["release_year"]).strip()
        if date_text:
            parts = date_text.split("-")
            date_key = date_mapping[(int(parts[0]), int(parts[1]), int(parts[2]))]
        elif year.isdigit():
            date_key = date_mapping[(int(year), None, None)]
        else:
            date_key = 1

        def number(column):
            value = str(row[column]).strip()
            return float(value) if value else None

        connection.execute(
            """
            INSERT INTO fact_movie_performance
            (movie_key, date_key, genre_key, director_key, company_key, country_key,
             budget, domestic_revenue, international_revenue, worldwide_revenue,
             profit, roi_pct, imdb_rating, vote_count, revenue_reconciliation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                movie_mapping[row["movie_id"]],
                date_key,
                genre_mapping[row["genre"]],
                director_mapping[row["director"]],
                company_mapping[row["production_company"]],
                country_mapping[row["country"]],
                number("budget"),
                number("domestic_revenue"),
                number("international_revenue"),
                number("worldwide_revenue"),
                number("profit"),
                number("roi_pct"),
                number("imdb_rating"),
                int(row["vote_count"]) if str(row["vote_count"]).isdigit() else None,
                row["revenue_reconciliation"],
            ),
        )

    connection.execute(
        "CREATE VIEW IF NOT EXISTS movie_performance AS "
        "SELECT m.movie_id, m.title, d.full_date, d.release_year, g.genre_name, "
        "dir.director_name, c.company_name, co.country_name, f.* "
        "FROM fact_movie_performance f "
        "JOIN dim_movie m ON m.movie_key=f.movie_key "
        "JOIN dim_date d ON d.date_key=f.date_key "
        "JOIN dim_genre g ON g.genre_key=f.genre_key "
        "JOIN dim_director dir ON dir.director_key=f.director_key "
        "JOIN dim_production_company c ON c.company_key=f.company_key "
        "JOIN dim_country co ON co.country_key=f.country_key"
    )
    connection.commit()
    counts = connection.execute(
        "SELECT COUNT(*) FROM fact_movie_performance"
    ).fetchone()[0]
    connection.close()
    print(f"Loaded {counts} fact rows into {DB}")


if __name__ == "__main__":
    main()
