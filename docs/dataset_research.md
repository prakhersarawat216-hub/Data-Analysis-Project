# Dataset Research

## IMDb Non-Commercial Datasets
- **Original source:** https://datasets.imdbws.com/
- **Documentation:** https://data.imdb.com/non-commercial-datasets/
- **Licence/usage:** IMDb states that these subsets are available for personal and non-commercial use, subject to terms and conditions. Commercial use requires separate licensing or permission.
- **Size:** Multiple gzip TSV files; `title.basics.tsv.gz`, `title.ratings.tsv.gz`, `title.crew.tsv.gz`, and related files are refreshed daily.
- **Available columns:** tconst, title type, primary title, original title, release year, runtime, genre, director IDs, average rating, and vote count.
- **Ratings:** Yes. `title.ratings.tsv.gz` contains average rating and number of votes.
- **Budgets/domestic/international/worldwide revenue:** No dedicated box-office fields in the core IMDb files.
- **Advantages:** Large, structured, daily-updated, stable identifiers, and directly linked rating data.
- **Limitations:** Non-commercial restriction, no box-office budget/revenue fields, and it requires joining multiple files.

## TMDB 5000 Movie Dataset
- **Original source:** https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
- **Licence/usage:** Kaggle-hosted dataset; the dataset's Kaggle page and underlying redistribution terms must be checked before use. It should not be assumed to be commercial-use ready.
- **Size:** Approximately 5,000 movies in two CSV files.
- **Available columns:** Budget, genres, homepage, keywords, original language, original title, overview, production companies, release date, revenue, runtime, spoken languages, status, tagline, title, vote average, and vote count.
- **Ratings:** Yes, as TMDB vote average and vote count.
- **Budget:** Yes.
- **Domestic/international revenue:** Not separated in the main common TMDB dataset fields.
- **Worldwide revenue:** A combined `revenue` field is available.
- **Advantages:** Contains budget, revenue, ratings, genres, dates, and production metadata in a compact dataset.
- **Limitations:** Around 5,000 rows, missing or zero financial values, no reliable domestic/international split, licensing uncertainty, and TMDB-derived values that need validation.

## The Movies Dataset
- **Original source:** https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
- **Licence/usage:** Kaggle-hosted public dataset; each source and Kaggle license entry must be verified before redistribution or commercial use.
- **Size:** Metadata on over 45,000 movies and 26 million ratings from over 270,000 users.
- **Available columns:** Links, movie metadata, credits, keywords, ratings, and related metadata across linked files.
- **Ratings:** Yes, in ratings and metadata files.
- **Budget:** Limited and mixed across source fields.
- **Domestic/international/worldwide revenue:** Limited or not separated consistently.
- **Advantages:** Broad coverage and rich metadata suitable for joining and rating analysis.
- **Limitations:** Large number of inconsistent, nested, missing, and historical fields; licences need source-specific review; financial fields are not consistently reliable.

## Source Selection for This Project
No real public dataset was downloaded in Phase 4 because the workspace started empty and source-specific licensing/download automation was not available. The project will use a labelled synthetic dataset for implementation and testing. Real-source fields will guide the schema and future public-data integration, but synthetic rows must not be presented as genuine industry records.
