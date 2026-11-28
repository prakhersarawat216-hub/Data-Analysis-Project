# Project Status

## Project
- **Project:** Movie Ratings and Box-Office Analysis
- **Phase:** 20 - Final Project Evaluation
- **Overall status:** Phase 20 complete

## Completed
- Inspected the workspace location and top-level contents.
- Checked for datasets, virtual environments, and installed Python packages.
- Read the attached 20-phase project brief.
- Prepared and verified the Phase 1 project definition.
- Recorded developer name: Prakher Sarawat.
- Prepared the Phase 2 synopsis and six-week timeline.
- Created and verified [docs/synopsis.md](docs/synopsis.md).
- Created the professional SRS with functional, non-functional, data, testing, and acceptance requirements.
- Created and verified [docs/SRS.md](docs/SRS.md).
- Researched and documented IMDb, TMDB 5000, and The Movies Dataset sources.
- Created and verified [docs/dataset_research.md](docs/dataset_research.md).
- Generated 10,250 labelled synthetic records with a fixed seed of 22026.
- Created [data/synthetic/generate_synthetic_movies.py](data/synthetic/generate_synthetic_movies.py).
- Created [data/synthetic/synthetic_movies_raw.csv](data/synthetic/synthetic_movies_raw.csv).
- Created a Markdown data dictionary for all 19 actual CSV columns.
- Created and verified [excel/Movie_Analysis_Data_Dictionary.xlsx](excel/Movie_Analysis_Data_Dictionary.xlsx) with 19 data rows and a Source sheet.
- Added [scripts/create_data_dictionary_excel.py](scripts/create_data_dictionary_excel.py) for reproducible Excel generation.
- Installed Pandas 3.1.1 in the existing Python environment.
- Created and ran [scripts/clean_movie_data.py](scripts/clean_movie_data.py).
- Created [data/processed/synthetic_movies_cleaned.csv](data/processed/synthetic_movies_cleaned.csv).
- Created [reports/synthetic_data_quality_report.csv](reports/synthetic_data_quality_report.csv).
- Created [reports/cleaning_issue_log.csv](reports/cleaning_issue_log.csv).
- Created the beginner-friendly star-schema and ER diagram in [docs/ER_Diagram.md](docs/ER_Diagram.md).
- Created SQLite DDL and executed it successfully.
- Created Oracle-compatible DDL.
- Created [sql/sqlite/movie_analysis.db](sql/sqlite/movie_analysis.db).
- Added [scripts/verify_sqlite_schema.py](scripts/verify_sqlite_schema.py).
- Loaded all 10,000 cleaned rows into the SQLite fact and dimension tables.
- Created and executed 12 analytical SQL statements.
- Created [sql/sqlite/analysis_queries.sql](sql/sqlite/analysis_queries.sql).
- Documented SQLite versus Oracle differences.
- Added [scripts/load_sqlite_star_schema.py](scripts/load_sqlite_star_schema.py) and [scripts/verify_sql_queries.py](scripts/verify_sql_queries.py).
- Installed Matplotlib and Seaborn.
- Created [scripts/python_eda.py](scripts/python_eda.py).
- Created [reports/kpis.json](reports/kpis.json) with genuine synthetic-data KPIs.
- Created and verified four PNG charts in [reports/charts/](reports/charts/).
- Installed Jupyter and nbconvert.
- Created [notebooks/Movie_Analysis.ipynb](notebooks/Movie_Analysis.ipynb).
- Executed the notebook twice from top to bottom; the normalized final notebook has 23 cells and zero error outputs.
- Installed Streamlit.
- Created [app/streamlit_app.py](app/streamlit_app.py) with Overview, Box-Office, Ratings, Genre, Director/Company, Movie Explorer, and Data Quality pages.
- Added release-year, genre, director, company, country, language, rating, and revenue filters.
- Verified the app compiles and served HTTP 200 on port 8756; the temporary server was stopped.
- Exported seven Power BI star-schema CSV files.
- Created DAX measures for totals, averages, profit, ROI, highest-grossing movie, and YoY growth.
- Created the manual Power BI setup and relationship guide.
- No `.pbix` file is claimed or created.
- Created the four-page Power BI report design specification with KPI cards, slicers, drill-through, tooltips, and currency warnings.
- Created [excel/Movie_Analysis.xlsx](excel/Movie_Analysis.xlsx) with all seven required sheets.
- Verified 10,250 raw rows and 10,000 cleaned rows in Excel.
- Added seven KPI formulas, two dashboard charts, filters, genre data validation, and conditional formatting.
- Added [scripts/create_excel_dashboard.py](scripts/create_excel_dashboard.py).
- Installed pytest and created 12 pipeline tests.
- Executed 12 tests successfully.
- Created [reports/test_results.csv](reports/test_results.csv) and JUnit XML evidence.
- Added [tests/test_pipeline.py](tests/test_pipeline.py) and the test-result export script.
- Created detailed [README.md](README.md), [.gitignore](.gitignore), and [requirements.txt](requirements.txt).
- Verified that installed Python requirements have no broken dependency conflicts.
- Created [docs/final_report.md](docs/final_report.md).
- Exported [docs/final_report.docx](docs/final_report.docx) with 73 paragraphs.
- Exported [docs/final_report.pdf](docs/final_report.pdf).
- The report uses only verified project evidence and does not include fabricated screenshots or results.
- Created [docs/viva_and_demo.md](docs/viva_and_demo.md) with 40 viva questions and answers.
- Added a two-minute project explanation and five-minute demonstration script.
- Created a working `.venv` and installed `requirements.txt`.
- Ran virtual-environment dependency, cleaning, SQLite, SQL, test, and compile checks.
- Fixed the schema verifier so it no longer deletes an existing populated database.
- Reran loading and verification: 10,000 facts, zero orphan facts, and 12/12 tests passing.
- Created [docs/final_evaluation.md](docs/final_evaluation.md) with evidence-based PASS/PARTIAL/FAIL findings.
- Overall evaluation: PARTIAL / Repository ready for academic demonstration.

## Pending
- No Phase 21 is defined in the project brief.

## Errors
- None during workspace inspection or Phase 1 preparation.

## Verification Evidence
- Workspace contained no existing project files or folders.
- No dataset files (`.csv`, `.xlsx`, `.xls`, `.json`, `.parquet`, `.db`, `.sqlite`, `.sqlite3`, or `.ipynb`) were found in the workspace.
- No `.venv`, `venv`, or `env` folder was found.
- Python 3.12.10 and pip 25.0.1 were available.
- Currently installed packages include NumPy, Plotly, openpyxl, SQLAlchemy, and supporting web packages, but not Pandas, Streamlit, Seaborn, Matplotlib, or Jupyter in the visible package list.
- Synthetic dataset verification: 10,250 rows; 250 duplicate movie IDs; 801 missing budgets; 704 missing ratings; 405 missing release dates; 1,012 non-positive budgets; 76 ratings outside 0-10; 527 negative-revenue rows; 843 worldwide-revenue reconciliation mismatches.
- Cleaning verification: 10,250 raw rows became 10,000 cleaned rows; 250 duplicates removed; duplicate IDs in cleaned data are zero; invalid budgets are cleared; 9,238 ratings are valid and 762 are missing or invalid; 773 reported-revenue mismatches remain flagged; 8,786 rows are prepared for ROI calculations.
- SQLite verification: seven tables created and the fact table has six declared foreign keys.
- SQL verification: 12 analytical statements passed; fact rows = 10,000; orphan facts = 0.
- EDA verification: four PNG charts exist and have non-zero image dimensions; budget-revenue correlation was recorded as 0.00493 for valid synthetic pairs.
- Phase 19 verification: `.venv` dependency check passes, cleaning produces 10,000 rows, 12 SQL statements pass, and 12/12 tests pass after fixing destructive schema verification.
- Notebook verification: 12 Markdown cells, 11 code cells, and zero execution error outputs.
- Streamlit verification: Python compilation passed and the temporary local server returned HTTP 200.
- Power BI verification: seven CSV exports exist; fact and movie tables contain 10,000 rows; no PBIX is claimed.
- Phase 13 report specification is complete; no PBIX execution or file creation is claimed.
- Excel verification: seven required sheets exist; 7 KPI formulas, 2 charts, 1 validation range, and conditional formatting were verified.
- Testing verification: 12/12 pytest checks passed in 1.55 seconds.
- Repository verification: README, .gitignore, requirements.txt, and organized folders exist; pip check reports no broken requirements.
- Report verification: Markdown, DOCX, and PDF files exist; DOCX contains 73 paragraphs and PDF/DOCX have non-zero sizes.
- Viva verification: 40 questions and answers, plus demonstration scripts, are present.
