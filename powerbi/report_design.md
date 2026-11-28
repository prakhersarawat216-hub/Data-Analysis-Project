# Power BI Report Design Specification

No `.pbix` file is claimed in this phase. This document provides the exact visual layout and interaction design for manual implementation in Power BI Desktop.

## Page 1 - Executive Overview

### KPI Cards
- Total Movies: `[Total Movies]`
- Total Worldwide Revenue: `[Total Worldwide Revenue]`
- Average IMDb Rating: `[Average IMDb Rating]`
- Year-over-Year Revenue Growth: `[Year-over-Year Revenue Growth]`

### Required Visuals
- Line chart for worldwide revenue by `dim_date[release_year]`.
- Top 10 movie bar chart with title and worldwide revenue.
- Genre revenue bar chart.
- Footer text: "Synthetic development data."

### Slicers
- Release year
- Genre
- Country
- Production company

## Page 2 - Box-Office Analysis

### Visuals
- Top-grossing movies bar chart.
- Genre-wise revenue column chart.
- Clustered column chart for domestic and international revenue.
- Scatter chart with budget on X-axis and worldwide revenue on Y-axis.
- KPI card for total domestic revenue.
- KPI card for total international revenue.

### Interactions
- Cross-filter from genre to top movies.
- Cross-filter from year to every box-office visual.
- Tooltip fields: title, director, company, release year, budget, domestic revenue, international revenue, and worldwide revenue.

## Page 3 - Ratings and Genre Analysis

### Visuals
- Average IMDb rating by genre.
- Rating distribution histogram or binned column chart.
- Top-rated movies table/bar chart with a 100,000-vote minimum.
- Rating-versus-revenue scatter chart.

### Interactions
- Filter by genre and year.
- Highlight genres in the scatter chart.
- Tooltip fields: title, rating, vote count, genre, and worldwide revenue.

## Page 4 - Director and Company Analysis

### Visuals
- Director-wise revenue column chart.
- Production-company revenue column chart.
- Company or director movie portfolio table.
- Revenue and ROI comparison chart.

### Drill-Through
Create a hidden or visible `Movie Detail` page with title, release year, genre, director, company, country, budget, domestic revenue, international revenue, worldwide revenue, profit, ROI, rating, vote count, and reconciliation status.

Enable drill-through from:
- Movie title
- Director name
- Production company

## Report-Wide Filters
- Release year
- Genre
- Director
- Production company
- Country
- Language
- Revenue reconciliation status

## Currency and Data Notes
- All currency measures reflect source synthetic values.
- Do not sum mixed-currency values until exchange-rate normalization is added.
- Synthetic movie titles and figures must have a visible synthetic-data label.
