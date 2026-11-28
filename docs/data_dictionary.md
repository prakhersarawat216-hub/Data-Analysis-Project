# Data Dictionary

Source: `data/synthetic/synthetic_movies_raw.csv`

All 19 fields are generated as synthetic test data. No synthetic record is an actual movie fact. Financial examples are in mixed source currencies and must not be compared until currency normalization is implemented.

| Column | Description | Data type | Example value | Unit / currency | Missing-value rule | Validation rule |
|---|---|---|---|---|---|---|
| movie_id | Unique synthetic movie identifier | String | SYN-00001 | None | Missing is invalid | Required; duplicate detection is performed, not silently removed |
| title | Synthetic display title | String | The Journey 00001 | None | Missing is invalid | Trim whitespace and preserve for display |
| release_date | Synthetic release date | ISO date string | 1998-11-18 | Calendar date | Blank is retained and flagged | Valid ISO YYYY-MM-DD and must match release_year |
| release_year | Year component of release | Integer/string | 1998 | Year | Blank or 0 is invalid | Four-digit year, generally 1888-2025 for this dataset |
| genre | Genre label | String | Action | None | Missing is invalid | Trim and map capitalization and Sci-Fi variants to canonical values |
| director | Director name | String | A. Director | None | Missing is invalid | Trim whitespace; synthetic names are labels, not real identities |
| production_company | Production-company name | String | North Star Pictures | None | Missing is invalid | Trim whitespace and normalize repeated company labels |
| budget | Production budget | Numeric/string | 45000000 | Source currency | Blank is retained; 0 or negative is invalid | Budget must be greater than 0 before ROI |
| domestic_revenue | Revenue in domestic market | Numeric/string | 82000000 | Source currency | Blank is retained | Must be greater than or equal to 0 when present |
| international_revenue | Revenue outside domestic market | Numeric/string | 91000000 | Source currency | Blank is retained | Must be greater than or equal to 0 when present |
| worldwide_revenue | Reported worldwide revenue | Numeric/string | 173000000 | Source currency | Blank is retained | Must reconcile with domestic plus international; mismatches are flagged |
| imdb_rating | Synthetic 0-10 audience rating | Numeric/string | 7.4 | Rating points, 0-10 | Blank is retained and excluded | Value must be between 0 and 10 inclusive |
| vote_count | Number of rating votes | Integer | 125000 | Votes | Missing or negative is invalid | Required for minimum-vote ranking; must be non-negative |
| runtime_minutes | Movie duration | Integer/string | 126 | Minutes | Missing or 0 is invalid | Expected range for testing: 40-300 minutes |
| language | Primary language label | String | English | None | Missing is invalid | Trim and map known capitalization variants |
| country | Country or production country label | String | USA | None | Missing is invalid | Map USA/US/United States and UK/United Kingdom |
| certification | Rating or certification category | String | PG-13 | None | Missing is allowed only if reported as Not Rated | Map to G, PG, PG-13, R, or Not Rated |
| currency | Financial source currency | ISO-like code | USD | Currency code | Missing is invalid for financial rows | Supported values: USD, EUR, GBP; normalize before aggregate comparisons |
| synthetic | Dataset provenance label | Boolean string | TRUE | None | Missing is invalid | Must remain TRUE for every synthetic record |
