# Loan Lottery · DAV mini project

**Import status: partial.** This repository currently contains the dependency list, source documentation, data dictionary and aggregate analysis results copied from the verified project archive. The source Excel workbook, cleaned loan CSV, notebook, dashboard HTML, complete reports and images still need to be uploaded. This repository is not yet a runnable copy of the project.

**Question:** Which characteristics were associated with historical loan default in the supplied workbook?

## Results
- 840 raw records, 800 distinct loans, 90 historical defaults.
- See `reports/tables/` for classification, regression and review simulation results.
- See `data/dataset_sources.md` for the source limitations and income-period assumptions.

## Running the complete project after import
Use Python 3.12, install dependencies with `python -m pip install -r requirements.txt`, and open `notebooks/Loan_Lottery_Analysis.ipynb` in Jupyter or VS Code. The full project also includes a standalone offline dashboard at `dashboard/interactive_dashboard.html`.

The workbook redistribution licence is undocumented; confirm permission before public redistribution. This is educational analysis, not a production lending decision system.
