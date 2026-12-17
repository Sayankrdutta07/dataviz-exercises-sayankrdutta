# Week 11 — Superstore Multi-Page Dashboard

## Run

```bash
pip install -r requirements.txt
streamlit run week11/app.py
```

## Dashboard structure

- `week11/app.py` — multi-page navigation
- `week11/utils.py` — cached dataset loader and KPI definitions
- `week11/pages/overview.py` — overview, time, state, region and segment analysis
- `week11/pages/products.py` — product and category profitability
- `week11/pages/discounts.py` — discount KPI analysis
- `data/superstore.csv` — Superstore dataset
- `notebooks/Week11_Superstore_Analysis_EXECUTED.ipynb` — executed analysis and figures
