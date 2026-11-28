import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "sql" / "sqlite" / "movie_analysis.db"
DDL = ROOT / "sql" / "sqlite" / "create_schema.sql"


def main():
    connection = sqlite3.connect(DB)
    connection.executescript(DDL.read_text(encoding="utf-8"))

    tables = [
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
        )
    ]
    foreign_keys = connection.execute(
        'SELECT COUNT(*) FROM pragma_foreign_key_list("fact_movie_performance")'
    ).fetchone()[0]
    connection.close()

    print("Tables:", ", ".join(tables))
    print("Fact foreign keys:", foreign_keys)
    print("Database:", DB)


if __name__ == "__main__":
    main()
