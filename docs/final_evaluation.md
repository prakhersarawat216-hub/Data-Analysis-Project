# Final Project Evaluation

## Evaluation Table

| Requirement | Status | Evidence | Remaining Work |
|---|---|---|---|
| Dataset | PARTIAL | `synthetic_movies_raw.csv` has 10,250 fixed-seed synthetic rows; source research covers three public datasets. | Download or integrate a licensed real public dataset if it is required, and normalize currency with documented exchange rates. |
| Python Cleaning | PASS | `clean_movie_data.py` ran; 10,250 raw rows became 10,000 cleaned rows; issue reports and 250-duplicate removal evidence exist. | Reinstall or activate `.venv` on another computer and rerun the pipeline. |
| SQL | PASS | SQLite database has seven tables, six fact foreign keys, 10,000 facts, zero orphan facts, and 12 passing analytical statements. | Execute Oracle DDL in an Oracle environment if that execution is required. |
| Star Schema | PASS | `ER_Diagram.md`, SQLite DDL, Oracle DDL, database, and dimension/fact exports provide the complete model. | Add a real date table and exchange-rate dimension if public financial data is integrated. |
| Streamlit | PASS | `app/streamlit_app.py` compiles and returned HTTP 200 on a temporary local server. Seven pages and filters are implemented. | Perform browser interaction testing for every control on the evaluator computer. |
| Jupyter Notebook | PASS | `notebooks/Movie_Analysis.ipynb` contains 23 cells, ran top to bottom, and had zero error outputs. | Reopen and rerun from a clean kernel in a fresh environment. |
| Power BI | PARTIAL | Seven star-schema CSV exports, DAX measures, setup guide, and report design exist. | Create and verify a real `.pbix` in Microsoft Power BI Desktop if available. |
| Excel | PASS | `excel/Movie_Analysis.xlsx` has all seven required sheets, 7 KPI formulas, 2 charts, filters, validation, and conditional formatting. | Add native PivotTables if the evaluator specifically requires Excel PivotTable objects rather than static pivot-style summaries. |
| Testing | PASS | `tests/test_pipeline.py` contains 12 pytest checks; `reports/test_results.csv` records 12 PASS results. | Add browser-level and performance tests if a later release expands scope. |
| Documentation | PASS | README, SRS, synopsis, dictionary, ER, reports, issue logs, and viva material are present. | Add genuine screenshots only after the dashboard and report are visually demonstrated. |
| GitHub | PARTIAL | README, `.gitignore`, requirements, organized folders, and source files exist. | Initialize Git and publish a repository only if the user requests it; no commit or remote is claimed. |
| Academic Report | PASS | Markdown, DOCX, and PDF reports exist and use the verified project evidence. | Insert institution-specific certificate, guide names, and genuine screenshots if required. |

## Project Strengths
- Synthetic data is clearly labelled and reproducible.
- Raw and processed data remain separate.
- Cleaning rules preserve missing and invalid values rather than inventing values.
- SQL, Python, and test evidence are repeatable.
- Cross-tool limitations are documented honestly.

## Remaining High-Priority Work
1. Decide whether a real public dataset should replace or supplement synthetic data.
2. Normalize mixed currencies before real financial conclusions.
3. Create a verified Power BI `.pbix` if Microsoft Power BI Desktop is available.
4. Add native Excel PivotTables and slicers if required by the evaluation rubric.
5. Initialize Git and publish only after repository credentials and remote details are explicitly supplied.
6. Add institution-specific report details and genuine screenshots.

## Overall Result
**PARTIAL / Repository Ready for Academic Demonstration**

The project is implementation- and evidence-ready for Python, SQL, Jupyter, Streamlit, Excel, and documentation components. Power BI and real-dataset coverage remain partial because the corresponding desktop tool and licensed source integration were not available.
