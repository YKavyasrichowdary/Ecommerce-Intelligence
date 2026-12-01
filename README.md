# E-Commerce Executive Intelligence

1,800 synthetic e-commerce transactions. Explore revenue, profit, orders, margin, product mix and regional performance.

## Run locally (Windows PowerShell)
```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown in the terminal (usually http://localhost:8501).

## Power BI
Import the CSV in `data/` and use the measures in `powerbi/DAX_MEASURES.md`. Suggested report layout: Executive overview: KPI cards, monthly revenue/profit trend, city revenue, product treemap. Product analysis: category profitability, units sold, discount analysis. Regional view: city and channel comparisons.

## Data integrity note
The included dataset is synthetic and created for portfolio demonstration. It is not real company, customer or patient data. Do not present the generated findings as facts about a real organization. The Power BI folder provides DAX and report instructions; a `.pbix` file is not included.
