# Movie Ratings and Box-Office Analysis

**Project No.:** 22  
**Developer:** Prakher Sarawat  
**Domain:** Sports and Entertainment

## Problem Statement
Movie producers and analysts need a reproducible way to examine relationships between audience ratings, budgets, genres, release years, directors, production companies, and box-office performance. This project creates a synthetic and public-source-aware analytical workflow that documents data quality and produces consistent results across Python, SQL, Excel, Streamlit, Jupyter, and Power BI support files.

## Objectives
- Process and validate at least 10,000 synthetic movie records.
- Calculate profit and ROI with documented rules.
- Produce Python, SQL, Streamlit, Excel, and Power BI deliverables.
- Reconcile cross-tool KPIs under the same definitions.
- Clearly distinguish synthetic records from real public datasets.

## Important Data Notice
The 10,250-row CSV is synthetic and was generated with fixed seed `22026`. It must not be presented as real movie facts or industry statistics. Financial values contain mixed currencies; do not compare or sum them as normalized currency until exchange-rate data is added.

## Technology
- Python 3.12
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Jupyter Notebook
- Streamlit
- SQLite
- Oracle-compatible SQL
- Microsoft Excel
- Microsoft Power BI Desktop

## Repository Structure
```text
Movie-Ratings-Box-Office-Analysis/
├── app/
├── data/
│   ├── raw/
│   ├── processed/
│   └── synthetic/
├── docs/
├── excel/
├── notebooks/
├── powerbi/
├── reports/
│   └── charts/
├── scripts/
├── sql/
│   ├── sqlite/
│   └── oracle/
├── tests/
├── PROJECT_STATUS.md
├── requirements.txt
└── README.md
```

## Installation on Windows
```powershell
cd C:\path\to\dataananprohrct
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Generate Synthetic Data
```powershell
python .\data\synthetic\generate_synthetic_movies.py
```

## Clean the Data
```powershell
python .\scripts\clean_movie_data.py
```

The pipeline reads the raw CSV and writes:
- `data/processed/synthetic_movies_cleaned.csv`
- `reports/synthetic_data_quality_report.csv`
- `reports/cleaning_issue_log.csv`

## Run Python EDA
```powershell
python .\scripts\python_eda.py
```

Outputs:
- `reports/kpis.json`
- Four PNG charts in `reports/charts`

## Run the Jupyter Notebook
```powershell
cd notebooks
jupyter notebook Movie_Analysis.ipynb
```

The executed notebook is also saved as `notebooks/Movie_Analysis.ipynb`.

## Run the Streamlit Dashboard
```powershell
streamlit run .\app\streamlit_app.py
```

Open the URL printed by Streamlit, usually `http://localhost:8501`. If that port is occupied, use:
```powershell
streamlit run .\app\streamlit_app.py --server.port=8756
```

## SQLite
```powershell
python .\scripts\verify_sqlite_schema.py
python .\scripts\load_sqlite_star_schema.py
python .\scripts\verify_sql_queries.py
```

The SQLite database is `sql/sqlite/movie_analysis.db`. Twelve analytical statements are in `sql/sqlite/analysis_queries.sql`.

Oracle DDL is in `sql/oracle/create_schema.sql`. It was not executed because no Oracle database was available. SQL differences are documented in `sql/SQLite_vs_Oracle.md`.

## Power BI
1. Run `python .\scripts\export_powerbi_csv.py`.
2. Import the seven CSV files in `powerbi`.
3. Create one-to-many relationships according to `powerbi/setup_guide.md`.
4. Copy measures from `powerbi/dax_measures.txt`.
5. Implement report pages using `powerbi/report_design.md`.

No `.pbix` file is claimed to exist unless it is separately created and verified.

## Excel
Run:
```powershell
python .\scripts\create_excel_dashboard.py
```

Open `excel/Movie_Analysis.xlsx`. The workbook includes Raw_Data, Cleaned_Data, Data_Dictionary, Data_Quality, KPI_Summary, Pivot_Analysis, and Dashboard sheets.

## Testing
```powershell
python .\scripts\run_tests_and_save_results.py
pytest -q tests/test_pipeline.py
```

Test evidence is saved in `reports/test_results.csv`.

## Dataset Sources
- IMDb Non-Commercial Datasets
- TMDB 5000 Movie Dataset on Kaggle
- The Movies Dataset on Kaggle

Licence and usage restrictions are documented in `docs/dataset_research.md`. A licence must be checked before redistribution or commercial use.

## Calculations
- Profit = Worldwide Revenue - Budget
- ROI (%) = ((Worldwide Revenue - Budget) / Budget) * 100
- ROI is not calculated for missing or non-positive budgets.
- Marketing, distribution, taxes, and financing costs are excluded.

## Limitations
- Synthetic records are not real movies or industry statistics.
- Financial values contain mixed currencies.
- Public datasets may have missing or inconsistent historical fields.
- Ratings can be affected by small or self-selected vote populations.
- Oracle and Power BI are documented or locally exported but require separate licensed tools for full execution.
