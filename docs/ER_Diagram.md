# Star-Schema Data Model

## Beginner-Friendly Explanation
Each row in the fact table represents one movie performance record. The surrounding dimension tables describe the movie, release date, genre, director, production company, and country. This structure avoids repeating names in every fact row and makes filtering and aggregation consistent.

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_MOVIE_PERFORMANCE : "release date"
    DIM_MOVIE ||--o{ FACT_MOVIE_PERFORMANCE : "movie"
    DIM_GENRE ||--o{ FACT_MOVIE_PERFORMANCE : "genre"
    DIM_DIRECTOR ||--o{ FACT_MOVIE_PERFORMANCE : "director"
    DIM_PRODUCTION_COMPANY ||--o{ FACT_MOVIE_PERFORMANCE : "company"
    DIM_COUNTRY ||--o{ FACT_MOVIE_PERFORMANCE : "country"

    DIM_MOVIE {
        INTEGER movie_key PK
        TEXT movie_id UK
        TEXT title
        TEXT language
        TEXT certification
        INTEGER runtime_minutes
    }
    DIM_DATE {
        INTEGER date_key PK
        TEXT full_date
        INTEGER release_year
        INTEGER release_month
        INTEGER release_day
    }
    DIM_GENRE {
        INTEGER genre_key PK
        TEXT genre_name UK
    }
    DIM_DIRECTOR {
        INTEGER director_key PK
        TEXT director_name UK
    }
    DIM_PRODUCTION_COMPANY {
        INTEGER company_key PK
        TEXT company_name UK
    }
    DIM_COUNTRY {
        INTEGER country_key PK
        TEXT country_name UK
    }
    FACT_MOVIE_PERFORMANCE {
        INTEGER movie_key FK
        INTEGER date_key FK
        INTEGER genre_key FK
        INTEGER director_key FK
        INTEGER company_key FK
        INTEGER country_key FK
        REAL budget
        REAL domestic_revenue
        REAL international_revenue
        REAL worldwide_revenue
        REAL profit
        REAL roi_pct
        REAL imdb_rating
        INTEGER vote_count
    }
```

## Primary and Foreign Keys
- `dim_movie.movie_key`, `dim_date.date_key`, `dim_genre.genre_key`, `dim_director.director_key`, `dim_production_company.company_key`, and `dim_country.country_key` are surrogate primary keys.
- `fact_movie_performance.movie_key` is both a fact-table key and a logical foreign key to `dim_movie.movie_key`.
- The remaining fact foreign keys link to their matching dimensions.
- Duplicate movie IDs are removed during the cleaning stage, so each fact row should map to one `dim_movie` row.

## Relationship Diagram
All dimensions use many-to-one relationships with the fact table. Each fact row refers to exactly one dimension row in each of the six dimensions.

## Design Scope
The model intentionally excludes unnecessary tables and does not claim that mixed-currency financial values are comparable. Currency normalization must be completed before cross-source revenue comparisons.
