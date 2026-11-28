PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS dim_movie (
    movie_key INTEGER PRIMARY KEY,
    movie_id TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    language TEXT,
    certification TEXT,
    runtime_minutes INTEGER,
    CHECK (runtime_minutes IS NULL OR runtime_minutes BETWEEN 40 AND 300)
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date TEXT,
    release_year INTEGER NOT NULL,
    release_month INTEGER,
    release_day INTEGER,
    CHECK (release_year BETWEEN 1888 AND 2025),
    CHECK (release_month IS NULL OR release_month BETWEEN 1 AND 12),
    CHECK (release_day IS NULL OR release_day BETWEEN 1 AND 31)
);

CREATE TABLE IF NOT EXISTS dim_genre (
    genre_key INTEGER PRIMARY KEY,
    genre_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_director (
    director_key INTEGER PRIMARY KEY,
    director_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_production_company (
    company_key INTEGER PRIMARY KEY,
    company_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_country (
    country_key INTEGER PRIMARY KEY,
    country_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS fact_movie_performance (
    movie_key INTEGER NOT NULL,
    date_key INTEGER NOT NULL,
    genre_key INTEGER NOT NULL,
    director_key INTEGER NOT NULL,
    company_key INTEGER NOT NULL,
    country_key INTEGER NOT NULL,
    budget REAL,
    domestic_revenue REAL,
    international_revenue REAL,
    worldwide_revenue REAL,
    profit REAL,
    roi_pct REAL,
    imdb_rating REAL,
    vote_count INTEGER,
    revenue_reconciliation TEXT,
    FOREIGN KEY (movie_key) REFERENCES dim_movie(movie_key),
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    FOREIGN KEY (genre_key) REFERENCES dim_genre(genre_key),
    FOREIGN KEY (director_key) REFERENCES dim_director(director_key),
    FOREIGN KEY (company_key) REFERENCES dim_production_company(company_key),
    FOREIGN KEY (country_key) REFERENCES dim_country(country_key),
    CHECK (budget IS NULL OR budget > 0),
    CHECK (domestic_revenue IS NULL OR domestic_revenue >= 0),
    CHECK (international_revenue IS NULL OR international_revenue >= 0),
    CHECK (worldwide_revenue IS NULL OR worldwide_revenue >= 0),
    CHECK (imdb_rating IS NULL OR imdb_rating BETWEEN 0 AND 10),
    CHECK (vote_count IS NULL OR vote_count >= 0),
    CHECK (roi_pct IS NULL OR budget IS NOT NULL)
);
