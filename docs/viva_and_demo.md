# Viva and Demonstration Material

## Two-Minute Project Explanation
"This project, Movie Ratings and Box-Office Analysis, studies relationships among movie ratings and commercial performance. It uses a labelled synthetic dataset with 10,250 rows for safe testing and a cleaning pipeline that documents duplicate, missing, invalid, and reconciliation issues. The cleaned data contains 10,000 rows and feeds a star schema in SQLite, 12 analytical SQL statements, Python EDA, a Jupyter notebook, Streamlit dashboard, Excel workbook, and Power BI support files. Profit is worldwide revenue minus budget, and ROI is not calculated for missing or non-positive budgets. A key limitation is that the synthetic financial values use mixed currencies, so they are not normalized for real commercial decisions."

## Five-Minute Demonstration Script
1. **0:00-0:45:** Open the workspace and explain the synthetic dataset and fixed seed.
2. **0:45-1:20:** Run `python .\scripts\clean_movie_data.py` and show the cleaned CSV and issue logs.
3. **1:20-2:00:** Run `python .\scripts\verify_sql_queries.py` and explain fact/dimension counts.
4. **2:00-2:40:** Run `streamlit run .\app\streamlit_app.py` and demonstrate year/genre filters.
5. **2:40-3:20:** Open `excel/Movie_Analysis.xlsx` and show the Dashboard and KPI sheets.
6. **3:20-4:00:** Open `notebooks/Movie_Analysis.ipynb` and show Markdown and executed charts.
7. **4:00-4:35:** Explain Power BI CSV, DAX, setup guide, and that no PBIX is claimed.
8. **4:35-5:00:** Run `python .\scripts\run_tests_and_save_results.py` and summarize 12 passing tests.

## Viva Questions and Answers

1. **What is the project objective?** It analyzes how ratings, budgets, genres, years, directors, companies, and markets relate to movie commercial performance.
2. **Why use synthetic data?** It provides safe, reproducible data for testing while real public datasets are researched and documented.
3. **What is a fixed random seed?** It is a starting value that makes random generated results reproducible.
4. **Why is 10,000 the minimum target?** It gives the project enough rows for meaningful filtering, grouping, and testing.
5. **What is the raw dataset?** It is the original generated CSV before cleaning.
6. **What is the cleaned dataset?** It contains validated and standardized records after duplicate removal and documented rules.
7. **What does profit mean here?** Worldwide revenue minus budget.
8. **What is ROI?** `((Worldwide Revenue - Budget) / Budget) * 100`.
9. **When is ROI not calculated?** When budget is missing, zero, or negative.
10. **What is Pandas used for?** Loading, transforming, filtering, grouping, and exporting tabular data.
11. **What is NumPy used for?** Numerical arrays and numerical operations.
12. **What is a duplicate record?** A repeated record identified by the same movie identifier or documented key.
13. **How does the project handle duplicates?** It retains one cleaned occurrence and documents each duplicate removed.
14. **What is missing-data imputation?** Replacing missing values with estimated values.
15. **Why avoid arbitrary imputation here?** It could create false financial or rating information.
16. **What is revenue reconciliation?** Comparing worldwide revenue with domestic plus international revenue.
17. **What happens when reconciliation fails?** The mismatch is retained and flagged, not silently rewritten.
18. **What is a star schema?** A fact table connected to descriptive dimension tables.
19. **What is the fact table?** `fact_movie_performance`, containing performance measures and foreign keys.
20. **What are dimensions?** Movie, date, genre, director, company, and country descriptions.
21. **Why use surrogate keys?** They provide stable integer joins independent of names.
22. **What is a foreign key?** A field that points to a primary key in another table.
23. **What is SQLite used for?** Local SQL execution and testing.
24. **How does Oracle differ from SQLite?** Oracle has enterprise features and types such as identity columns and `NUMBER`; SQLite uses simpler local types.
25. **What is a CTE?** A Common Table Expression that defines a named temporary query result.
26. **What is `RANK`?** A window function that ranks rows within a partition, allowing gaps in ranking values.
27. **What is `LAG`?** A window function that reads a previous row's value by an ordered position.
28. **What is a DAX measure?** A formula used in Power BI to calculate values in report context.
29. **What is a slicer?** A visual control that filters report data interactively.
30. **What is drill-through?** Navigation from a summarized item to a detail page for that item.
31. **What is a Streamlit filter?** A sidebar or page control that filters the displayed data and charts.
32. **What is cross-tool reconciliation?** Verifying that the same KPI definitions give the same totals in separate tools.
33. **What is a data dictionary?** Documentation of each column, type, unit, example, missing rule, and validation rule.
34. **What is an issue log?** A record of detected issues, applied rules, affected rows, and explanations.
35. **What is the Pearson correlation used for?** It measures the linear relationship between numeric variables.
36. **Does correlation prove causation?** No.
37. **Why do highly rated movies not always earn high revenue?** Marketing, release timing, budget, audience reach, distribution, and genre demand can differ.
38. **What is an acceptance criterion?** A measurable condition that determines whether a requirement is complete.
39. **How many tests pass?** Twelve pytest checks pass.
40. **What is the main limitation?** Synthetic records and mixed-currency values cannot support real commercial conclusions.
