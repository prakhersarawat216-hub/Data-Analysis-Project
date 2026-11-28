from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "final_report.md"


def main():
    report = """# Movie Ratings and Box-Office Analysis

## Cover Page
**Project No.:** 22  
**Project Title:** Movie Ratings and Box-Office Analysis  
**Domain:** Sports and Entertainment  
**Developer:** Prakher Sarawat  
**Operating System:** Windows 11  
**Development Environment:** Visual Studio Code

## Certificate Placeholder
This report can include an institution-specific certificate signed by the project guide and head of department.

## Acknowledgement
The developer acknowledges the use of publicly accessible movie-dataset documentation, Python data-analysis libraries, SQLite, Microsoft Excel, Streamlit, and Microsoft Power BI concepts. No proprietary dataset or confidential source was used.

## Abstract
This project defines and implements an end-to-end movie-analytics system for studying ratings and box-office performance. It includes a fixed-seed synthetic dataset, documented data-quality rules, cleaning pipeline, star schema, SQLite database, SQL analyses, Python EDA, Jupyter notebook, Streamlit dashboard, Power BI support files, Excel workbook, tests, and academic documentation. The synthetic data contains 10,250 raw rows and 10,000 cleaned rows after 250 duplicate removals. Twelve pytest checks pass. No real-industry statistics are claimed.

## 1. Introduction
Movie ratings measure audience response, while budgets and revenue measure commercial performance. This project compares these dimensions by genre, year, director, production company, country, and language.

## 2. Problem Statement
Movie producers and analysts need dependable ways to understand how ratings, budgets, genres, directors, release years, and markets relate to commercial performance. The project provides a reproducible, documented workflow for answering those questions.

## 3. Objectives
1. Build a reproducible dataset pipeline.
2. Clean and validate records with documented rules.
3. Calculate profit and ROI only for valid positive budgets.
4. Provide consistent analytical outputs across project tools.

## 4. Literature and Dataset Review
IMDb non-commercial datasets provide ratings and metadata but limited box-office fields. TMDB 5000 and The Movies Dataset provide movie metadata and some financial fields but require licence review and careful field validation. Full source and limitation details are in `docs/dataset_research.md`.

## 5. Methodology
1. Inspect and document the workspace.
2. Research and label datasets.
3. Generate and validate synthetic data.
4. Clean values and write issue logs.
5. Build a star schema and load SQLite.
6. Run SQL and Python analyses.
7. Build notebook, Streamlit, Power BI support, and Excel deliverables.
8. Execute tests and maintain project status.

## 6. System Architecture
The architecture flows from raw synthetic CSV data to a cleaning pipeline, processed CSV, star-schema database, analytical engines, dashboards, and reports. Raw data remains separate from processed data.

## 7. Database Design
The fact table is `fact_movie_performance`. Dimensions are movie, date, genre, director, production company, and country. SQLite verification found seven tables and six foreign keys. Oracle-compatible DDL is provided but not executed.

## 8. Data Cleaning
The cleaning pipeline removed 250 duplicate occurrences, cleared invalid budgets and ratings, retained missing values without arbitrary imputation, normalized genre and country variants, and retained revenue mismatches as flags.

## 9. Exploratory Data Analysis
The cleaned dataset contains 10,000 rows. The generated KPI summary reports a median worldwide revenue of 516.8 million synthetic units and a valid budget/revenue Pearson correlation of 0.00493. Four PNG charts cover year trends, genre revenue, budget/revenue relationship, and top-grossing titles.

## 10. SQL Analysis
Twelve SQLite statements cover selection, filtering, grouping, having, joins, subqueries or CTEs, ranking, lag, and year/genre analyses. All statements passed with zero orphan facts.

## 11. Streamlit Dashboard
The Streamlit app includes overview, box-office, ratings, genre, director/company, movie explorer, and data-quality pages. Filters update displayed tables and charts.

## 12. Power BI Dashboard
The project provides clean star-schema CSV exports, relationship instructions, DAX measures, and report design specifications. It does not claim an executed `.pbix` file.

## 13. Excel Analysis
The workbook contains Raw_Data, Cleaned_Data, Data_Dictionary, Data_Quality, KPI_Summary, Pivot_Analysis, and Dashboard sheets. It includes formulas, charts, filters, validation, and conditional formatting.

## 14. Testing
Twelve pytest checks cover loading, IDs, duplicates, ratings, budgets, revenues, dates, reconciliation, relationships, KPI totals, ROI, and missing values. All 12 passed.

## 15. Results and Insights
- 250 duplicate records were removed.
- 773 reported worldwide-revenue mismatches remain flagged in the clean dataset.
- Synthetic genre averages and rankings are available in `reports/kpis.json`.
- 8,786 cleaned rows support ROI calculations under valid budget and revenue conditions.

## 16. Limitations
- Synthetic data must not be treated as real records.
- Currency values are mixed and not normalized.
- Public datasets differ in coverage and licence conditions.
- Marketing and distribution costs are excluded.
- Oracle and Power BI Desktop execution require external licensed environments.

## 17. Future Scope
Future work can add exchange-rate normalization, real licensed public data, inflation adjustment, marketing cost fields, forecasting, authentication, and automated data refresh.

## 18. Conclusion
The project delivers a documented and tested movie-analytics foundation suitable for academic evaluation, portfolio presentation, and further development. Synthetic limitations and verification evidence are clearly preserved.

## 19. References
1. IMDb Non-Commercial Datasets: https://datasets.imdbws.com/
2. IMDb Dataset Documentation: https://data.imdb.com/non-commercial-datasets/
3. TMDB 5000 Movie Dataset: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
4. The Movies Dataset: https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
5. Pandas, Streamlit, Plotly, SQLite, Jupyter, and openpyxl project documentation.
"""
    OUTPUT.write_text(report, encoding="utf-8")
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
