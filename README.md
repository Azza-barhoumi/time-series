# Monthly Gold Price Time Series Analysis & Forecasting (2000–2026)

A complete, reproducible Box-Jenkins time-series analysis and forecasting project for **Time Series Analysis and Forecasting** (Tunis Business School).

## Project Structure

- `data/gold_prices_monthly.csv` — Monthly gold prices (USD per troy ounce), sourced from `datasets/gold-prices` (World Gold Council / LBMA historical records). Analysis uses Jan 2000 – Oct 2026 ($N = 322$ observations).
- `src/analysis.py` — Standalone Python script reproducing all statistical tests, model comparisons, diagnostics, and 300-DPI figures.
- `notebooks/gold_price_time_series_analysis.ipynb` — Complete, executed Jupyter Notebook with Markdown explanations, code, visualizations, and interpretations.
- `figures/` — Publication-quality figures referenced by the notebook and LaTeX report.
- `report/main.tex` — Self-contained LaTeX academic report following the course syllabus structure.
- `requirements.txt` — Python dependencies.

## Key Results

- **Selected Model:** $\text{ARIMA}(0,1,1)$ with drift on $\ln(P_t)$ (AIC $= -1174.97$, BIC $= -1163.77$).
- **Diagnostics:** Ljung-Box $Q(10) = 5.22$ ($p = 0.876$), $Q(20) = 17.02$ ($p = 0.652$).
- **12-Month Out-of-Sample Accuracy (Nov 2025 – Oct 2026):** RMSE $= \$388.69$, MAE $= \$328.47$, MAPE $= 7.21\%$.

## Execution

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/analysis.py
```

To compile the LaTeX report (requires `pdflatex`):

```bash
cd report && pdflatex main.tex && pdflatex main.tex
```
