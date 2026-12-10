# Loan Lottery · DAV mini project

**Question:** Which characteristics were associated with historical loan default in the supplied workbook?

## Open the dashboard
Download or clone the entire repository. Open `dashboard/interactive_dashboard.html` in a modern browser. The original standalone dashboard is preserved in three compressed assets; the HTML loader reconstructs it in the browser. To restore the original single-file HTML byte for byte, from the repository root run:

```cmd
python dashboard/restore_dashboard.py
```

Then open `dashboard/interactive_dashboard.html`. The script verifies the original SHA-256 before writing. The five views are designed to work offline. Change loan purpose, income interpretation or review capacity. Models and clusters show the fixed training run.

## Windows 11 / VS Code (CMD)
Open the downloaded Loan-Lottery-DAV folder in VS Code. Install Microsoft's Python and Jupyter extensions. From the integrated Command Prompt run:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Open `notebooks/Loan_Lottery_Analysis.ipynb`, choose Select Kernel → Python Environments → .venv → Run All. Experiment 2 should report 840 raw rows and 800 distinct loans. Fresh charts and tables go into `visualizations/` and `reports/tables/`.

## Colab
[Open the executed notebook in Google Colab](https://colab.research.google.com/github/adityad75214-hub/Loan-Lottery-DAV/blob/main/notebooks/Loan_Lottery_Analysis.ipynb). Saved outputs are included. To rerun, provide a ZIP containing the original workbook at the expected project path when prompted by the first cell. Hosted Colab execution has not been separately tested.

## Demonstrate in class
Open Risk signals, compare outcome violins, and switch income interpretation. Open Models and explain how 89% accuracy can coincide with zero detected defaults. In Review simulation, compare the three counts at capacity 40, then change it to 20.

## Files
- `data/`: original Excel workbook, cleaned CSV, definitions and provenance.
- `notebooks/`: all 12 experiments with saved outputs.
- `reports/`: PDF report, editable PowerPoint, viva guide and complete evidence tables.
- `visualizations/`: all 13 original images, including dashboard captures.
- `dashboard/`: HTML loader, original compressed dashboard assets, restoration script and optional Streamlit viewer.

Optional local Streamlit viewer:

```cmd
.venv\Scripts\python.exe -m pip install streamlit
.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

## Verification
The 12 code cells were rerun successfully in the verified project archive. The original dashboard payload was reconstructed and matched the original HTML byte for byte. The original datasets, executed notebook, report assets and all visualization images were uploaded with matching Git blob hashes. The new browser loader and hosted Colab path have not been separately browser-tested. The workbook redistribution licence is undocumented; confirm permission for public redistribution. Educational historical loan-default analysis only.
