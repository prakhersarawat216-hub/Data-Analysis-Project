# Debugging and Error Handling

## Windows Virtual Environment
Create and activate the environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Verification Commands
```powershell
python .\scripts\clean_movie_data.py
python .\scripts\python_eda.py
python .\scripts\verify_sqlite_schema.py
python .\scripts\load_sqlite_star_schema.py
python .\scripts\verify_sql_queries.py
python .\scripts\run_tests_and_save_results.py
python -m py_compile .\app\streamlit_app.py
```

## Error Handling Rules
- Read the complete traceback before changing code.
- Identify the first actual failing line and root cause.
- Preserve raw data and working features.
- Report missing dependencies explicitly.
- Do not replace invalid source values with arbitrary defaults.
- Retest the affected command after a fix.
- Update project status and documentation with verification evidence.

## Phase 19 Recorded Checks
- Missing packages were installed only after the project required them.
- A shell quoting error in SQLite verification was replaced by a separate Python verification script.
- Streamlit ports 8501 and 8502 were occupied, so HTTP verification used port 8756 and then stopped the server.
- The Jupyter notebook was normalized for missing cell IDs and executed again with zero error outputs.
