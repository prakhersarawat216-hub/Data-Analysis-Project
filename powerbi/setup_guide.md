# Power BI Desktop Setup Guide

## Scope
This guide prepares a manual Power BI implementation from the project CSV exports. It does not claim that a `.pbix` file exists unless one is created and verified later.

## 1. Create a New Report
1. Open Microsoft Power BI Desktop.
2. Select **File > Import > Power Query** only if a saved template is available; otherwise select **Get data > Text/CSV**.
3. Create a folder named `Power BI Movie Analysis`.

## 2. Import CSV Files
Import these files as separate tables:
- `dim_movie.csv`
- `dim_date.csv`
- `dim_genre.csv`
- `dim_director.csv`
- `dim_production_company.csv`
- `dim_country.csv`
- `fact_movie_performance.csv`

Use **Transform data** for each table and verify column data types:
- Keys: Whole number.
- Text fields: Text.
- Financial fields and rating: Decimal number.
- Vote count: Whole number.

## 3. Create Relationships
Open **Model view** and create one-to-many relationships from each dimension key to the matching fact key:
- `dim_movie[movie_key] -> fact_movie_performance[movie_key]`
- `dim_date[date_key] -> fact_movie_performance[date_key]`
- `dim_genre[genre_key] -> fact_movie_performance[genre_key]`
- `dim_director[director_key] -> fact_movie_performance[director_key]`
- `dim_production_company[company_key] -> fact_movie_performance[company_key]`
- `dim_country[country_key] -> fact_movie_performance[country_key]`

Set relationship cardinality to **One to many** and filter direction to **Single** from dimension to fact.

## 4. Format the Date Table
1. Set `dim_date[full_date]` to Date.
2. Set `release_year`, `release_month`, and `release_day` to Whole number.
3. Mark `dim_date` as a date table using `full_date` if Power BI Desktop accepts the calendar.
4. Keep the synthetic unknown-date record separate because `1900` is a documented surrogate and should not be mistaken for a real movie release.

## 5. Add DAX Measures
Open **Table tools > New measure** while the fact table is selected. Copy each measure from `dax_measures.txt`.

## 6. Recommended Visual Formatting
- Use a dark navy executive theme.
- Format financial measures as whole numbers with thousand separators.
- Format rating measures to two decimal places.
- Format ROI as a percentage.
- Use title, legend, axis, and tooltip labels.
- Add a visible subtitle that says "Synthetic development data".

## 7. Suggested Report Pages
1. Executive overview: KPI cards and yearly revenue.
2. Box-office: top movies, genre revenue, domestic/international revenue, and budget scatter.
3. Ratings and genre: average rating, distribution, top-rated movies, and rating/revenue scatter.
4. Director/company: director revenue, company portfolio, and ROI.

## 8. Interactivity
- Add slicers for year, genre, director, company, country, and language.
- Enable cross-filtering for report visuals.
- Add drill-through to a movie-detail page.
- Add tooltips for title, rating, vote count, budget, revenue, and reconciliation status.

## 9. Currency Limitation
The synthetic CSV contains mixed currencies. Power BI must not present summed revenue as normalized currency without a documented exchange-rate table and conversion process.
