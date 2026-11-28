# Software Requirements Specification

## 1. Introduction

### 1.1 Project Information
- **Project number:** 22
- **Project title:** Movie Ratings and Box-Office Analysis
- **Developer:** Prakher Sarawat
- **Domain:** Sports and Entertainment

### 1.2 Purpose
This document defines the functional and non-functional requirements for the movie-analytics project. It is intended for the student developer, faculty evaluators, technical reviewers, and end users who need to understand the system's required behavior and measurable acceptance criteria.

### 1.3 System Overview
The system imports real public movie data or labelled synthetic data, cleans and validates records, stores them in a star schema, calculates movie-performance metrics, and presents consistent results through Python, SQL, Excel, Streamlit, and Power BI supporting files.

### 1.4 Definitions
- **Domestic revenue:** Revenue earned in the domestic market.
- **International revenue:** Revenue earned outside the domestic market.
- **Worldwide revenue:** Domestic revenue plus international revenue.
- **Profit:** Worldwide revenue minus budget.
- **ROI:** `(Worldwide Revenue - Budget) / Budget * 100`.
- **Valid budget:** A budget greater than zero.
- **Minimum vote threshold:** A documented minimum vote count used before ranking highly rated movies.

## 2. Overall Description

### 2.1 Users
- B.Tech student for academic implementation and viva.
- Faculty evaluator for verification and review.
- Data analyst for trend and portfolio analysis.
- Movie-business stakeholder for revenue and genre comparisons.

### 2.2 Constraints
- Financial values must use a documented and consistent currency.
- Marketing, distribution, tax, and financing costs are not included unless explicitly added later.
- Real public datasets must be distinguished from synthetic records.
- Missing or invalid data must not be silently replaced with arbitrary values.
- Oracle and Power BI outputs may require licensed software that is not installed in the current environment.

## 3. Functional Requirements

| ID | Requirement | Acceptance Criteria |
|---|---|---|
| FR1 | Import movie datasets. | The pipeline loads valid CSV or Excel inputs and reports file name, schema, rows, and load status. Unsupported or malformed inputs produce an explicit error. |
| FR2 | Clean and validate movie records. | The pipeline detects and processes duplicates, missing values, invalid ratings, invalid financial values, invalid dates, runtime errors, and inconsistent categories according to documented rules. |
| FR3 | Analyze budgets and revenues. | Profit and worldwide-revenue reconciliation use the same definitions across all tools. Reconciliation differences are reported rather than silently adjusted. |
| FR4 | Analyze ratings and votes. | Highest-rated reports require a documented minimum vote threshold. Missing ratings are excluded from rating averages and rankings. |
| FR5 | Analyze genres and release years. | Genre and year summaries retain meaningful labels and show counts and aggregate metrics. Inconsistent genre names are standardized by a documented mapping. |
| FR6 | Calculate box-office performance metrics. | Profit is worldwide revenue minus budget. ROI is calculated only for budgets greater than zero. Currency units are consistent in financial summaries. |
| FR7 | Generate interactive visualizations. | Required Python and Streamlit charts render successfully from validated data and include labels, legends, and tooltips where appropriate. |
| FR8 | Filter movies dynamically. | Dashboards accept year, genre, director, company, country, language, rating, and revenue filters; every KPI and chart updates from the same filtered dataset. |
| FR9 | Export analytical results. | Users can export filtered results or analytical tables to a supported file format with the active filter context preserved. |
| FR10 | Compare results across tools. | Python, SQL, Excel, and dashboard KPIs reconcile for identical filters and metric definitions, with differences documented and justified. |

## 4. Data and Processing Requirements

| ID | Requirement | Acceptance Criteria |
|---|---|---|
| D1 | Retain raw data. | Raw source files remain unchanged and are stored separately from cleaned or processed outputs. |
| D2 | Detect duplicates. | Duplicate detection uses a documented identifier or identifier combination and reports affected rows. |
| D3 | Validate release dates. | Invalid dates and years that do not match release dates are identified in the issue log. |
| D4 | Validate ratings. | Ratings below 0 or above 10 are rejected or flagged; missing ratings remain missing. |
| D5 | Validate financial values. | Negative and implausible financial values are flagged. Missing budgets and revenues remain missing unless a source explicitly permits documented imputation. |
| D6 | Reconcile worldwide revenue. | Domestic plus international revenue is compared with worldwide revenue. Differences are reported and reconciliation rules are documented. |
| D7 | Maintain an issue log. | Every cleaning category records the issue, rule, affected-row count, and explanation. |

## 5. Non-Functional Requirements

| ID | Category | Requirement | Acceptance Criteria |
|---|---|---|---|
| NFR1 | Performance | The synthetic dataset of at least 10,000 records must load and produce core summaries within 60 seconds on the target Windows development computer. | Measured with a documented command and passed 3 of 3 repeated executions. |
| NFR2 | Reliability | Cleaning must return consistent results for identical inputs and seed values. | Two executions produce the same cleaned row counts and KPI totals. |
| NFR3 | Usability | The dashboard and documentation must use clear labels and beginner-readable explanations. | A new user can find the overview, apply a filter, and export results using the documented steps. |
| NFR4 | Data accuracy | Calculations must follow documented formulas and preserve missing or invalid values. | Test cases verify profit, ROI, averages, ranking thresholds, and reconciliation behavior. |
| NFR5 | Maintainability | Configuration, cleaning logic, SQL, and documentation must be separated into logical files. | A reviewer can locate the pipeline, tests, schema, dashboard, and report files from the repository structure. |
| NFR6 | Reproducibility | Data generation and analysis must use fixed parameters and documented commands. | A clean environment can restore dependencies and rerun core tests from the README. |
| NFR7 | Security | The repository must not contain credentials, tokens, private keys, or private data. | Automated and manual repository checks find no secret files or credential values. |
| NFR8 | Portability | Core scripts must run on Windows 11 using relative paths. | No absolute source-workspace path is required for data loading or outputs. |

## 6. Testing Requirements

At least 12 tests must cover loading, identifiers, duplicates, ratings, financial values, dates, revenue reconciliation, relationships, cross-tool KPIs, invalid budgets, missing values, and reproducibility. Test evidence must be saved in `reports/test_results.csv`.

## 7. Project Deliverables
- Phase 1 project definition.
- Phase 2 synopsis and timeline.
- Data research and synthetic data.
- Data dictionary and data-quality report.
- Cleaning pipeline.
- SQLite database and Oracle-compatible scripts.
- Python EDA and Jupyter notebook.
- Streamlit dashboard.
- Power BI setup files and DAX measures.
- Excel workbook and dashboard.
- Test suite and test results.
- README, final report, and viva material.

## 8. Acceptance Summary
The project is acceptable only when actual files and test evidence demonstrate the core requirements, cross-tool calculations reconcile under stated definitions, and unresolved limitations are documented. Synthetic and actual data must never be presented as the same category.
