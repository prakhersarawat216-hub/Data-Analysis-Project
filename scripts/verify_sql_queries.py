import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "sql" / "sqlite" / "movie_analysis.db"
QUERY_FILE = ROOT / "sql" / "sqlite" / "analysis_queries.sql"


def main():
    connection = sqlite3.connect(DB)
    text = QUERY_FILE.read_text(encoding="utf-8")
    statements = []
    for chunk in text.split(";"):
        chunk = chunk.strip()
        if chunk:
            statements.append(chunk)

    for index, statement in enumerate(statements, start=1):
        rows = connection.execute(statement).fetchall()
        print(f"Query {index:02d}: PASS ({len(rows)} result rows)")

    fact_count = connection.execute(
        "SELECT COUNT(*) FROM fact_movie_performance"
    ).fetchone()[0]
    orphan_count = connection.execute(
        """
        SELECT COUNT(*)
        FROM fact_movie_performance f
        LEFT JOIN dim_movie m ON m.movie_key = f.movie_key
        WHERE m.movie_key IS NULL
        """
    ).fetchone()[0]
    print(f"Fact rows: {fact_count}")
    print(f"Orphan facts: {orphan_count}")
    connection.close()


if __name__ == "__main__":
    main()
