# Loan Lottery · DAV mini project

**Import status: partial.** The repository contains the complete 12-experiment notebook source (saved execution outputs omitted), dependency list, source documentation, data dictionary, aggregate analysis tables and optional Streamlit viewer source. The original workbook, cleaned CSV, standalone dashboard HTML, PDF reports, presentation, row-level result tables and image assets remain to be transferred. The notebook requires the original workbook or complete project ZIP to run.

**Question:** Which characteristics were associated with historical loan default in the supplied workbook?

## Open in Colab
[Open the notebook in Google Colab](https://colab.research.google.com/github/adityad75214-hub/Loan-Lottery-DAV/blob/main/notebooks/Loan_Lottery_Analysis.ipynb). Run all cells, and when prompted, upload the complete project ZIP containing the original workbook. Colab execution has not been separately tested.

## Run locally
Place the original workbook at `data/Loan_Lottery_original.xlsx`. From the repository root, install dependencies with `python -m pip install -r requirements.txt`. Open `notebooks/Loan_Lottery_Analysis.ipynb` in Jupyter or VS Code and run all cells. Fresh charts and tables are generated into `visualizations/` and `reports/tables/`. The cleaned CSV is generated into `data/loans_clean.csv`.

## Dashboard
The optional Streamlit viewer requires `dashboard/interactive_dashboard.html` from the complete ZIP. The HTML works offline on its own. Install Streamlit separately if using the viewer.

## Results
- 840 raw records, 800 distinct loans, 90 historical defaults.
- See `reports/tables/` for classification, regression, clustering, quartile and review simulation results.
- See `data/dataset_sources.md` for source limitations and income-period assumptions.

The workbook redistribution licence is undocumented; confirm permission before public redistribution. Educational historical loan-default analysis only.
