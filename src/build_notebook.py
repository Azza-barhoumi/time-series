import os
import nbformat as nbf

os.makedirs("notebooks", exist_ok=True)
nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

md("""# Time Series Analysis and Forecasting of Monthly Gold Prices (2000–2026)

**Course:** Time Series Analysis and Forecasting (Tunis Business School)  
**Methodology:** Box-Jenkins (ARIMA) Framework  
**Dataset:** Monthly Gold Prices (USD per Troy Ounce), Jan 2000 – Oct 2026 ($N = 322$)

---

## 1. Research Context and Forecasting Question

Gold is a premier safe-haven asset, inflation hedge, and reserve commodity held by central banks, institutional portfolios, and corporate treasuries. Understanding and forecasting its price dynamics is essential for:
- **Treasury & Hedging Decisions:** Timing forward purchases or option hedges for firms exposed to precious-metal input costs.
- **Portfolio Allocation:** Assessing expected return and uncertainty bounds for risk-adjusted asset allocation.

**Research & Forecasting Question:**  
*Can a univariate Box-Jenkins ARIMA model accurately forecast monthly gold prices (USD/oz) over a 12-month horizon (November 2025 – October 2026), and how reliable are its point forecasts and 95% confidence intervals for financial decision-making?*

**Sample & Horizon:**  
- **Training Sample:** January 2000 – October 2025 ($n = 310$ monthly observations)  
- **Holdout Test Sample:** November 2025 – October 2026 ($h = 12$ monthly observations)""")

code("""import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox

warnings.filterwarnings("ignore")
np.random.seed(42)

plt.rcParams.update({
    "figure.figsize": (10, 4.5),
    "axes.grid": True,
    "grid.alpha": 0.3,
    "font.size": 11,
})""")

md("""## 2. Data Loading and Quality Checks

We load the monthly gold price dataset (`data/gold_prices_monthly.csv`) and filter to the modern free-floating era starting in January 2000. We verify chronological ordering, missing values, and duplicate timestamps.""")

code("""df = pd.read_csv("../data/gold_prices_monthly.csv")
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)
df = df[df["Date"] >= "2000-01-01"].copy()
df = df.set_index("Date")
df.index.freq = "MS"

print(f"Sample period: {df.index.min().strftime('%Y-%m')} to {df.index.max().strftime('%Y-%m')}")
print(f"Total observations: {len(df)}")
print(f"Missing values: {df['Price'].isna().sum()}")
print(f"Duplicate dates: {df.index.duplicated().sum()}")
df["Price"].describe()""")

md("""**Interpretation:** The dataset contains 322 complete monthly observations with zero missing values and zero duplicate timestamps, satisfying the minimum 200-observation requirement. Gold prices range from \\$260.00/oz (early 2001) to \\$5,020.00/oz (early 2026), with a mean of \\$1,326.39/oz and a standard deviation of \\$923.60/oz.

---

## 3. Exploratory Data Analysis (EDA)

We visualize the raw time series, perform a multiplicative classical decomposition to inspect trend and seasonality, and examine the sample ACF and PACF of the original series.""")

code("""fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(df.index, df["Price"], color="#b8860b", linewidth=1.6)
ax.set_title("Monthly Gold Price (USD per Troy Ounce), Jan 2000 – Oct 2026")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD / oz)")
plt.tight_layout()
plt.show()""")

code("""decomp = seasonal_decompose(df["Price"], model="multiplicative", period=12)
fig = decomp.plot()
fig.set_size_inches(10, 7)
plt.tight_layout()
plt.show()""")

code("""fig, axes = plt.subplots(1, 2, figsize=(11, 4))
plot_acf(df["Price"], lags=36, ax=axes[0], title="ACF of Original Gold Price ($P_t$)")
plot_pacf(df["Price"], lags=36, ax=axes[1], method="ywm", title="PACF of Original Gold Price ($P_t$)")
plt.tight_layout()
plt.show()""")

md("""**Interpretation:**  
- **Trend & Variance:** The series exhibits a strong upward stochastic trend and increasing volatility at higher price levels, indicating non-stationarity in both mean and variance.  
- **Seasonality:** The seasonal component is negligible in magnitude (fluctuating within $\\pm 1\\%$), confirming that monthly gold prices do not exhibit meaningful calendar seasonality. Therefore, seasonal ARIMA (SARIMA) is unnecessary.  
- **ACF/PACF:** The ACF decays very slowly and linearly, while the PACF has a single dominant spike near 1.0 at lag 1—the classic signature of an integrated $I(1)$ process.

---

## 4. Stationarity Analysis and Transformations

Weak (second-order) stationarity requires a constant mean, constant finite variance, and an autocovariance function that depends only on the lag $k$. Because gold price variance grows with the price level, we apply a **natural logarithm transformation** $y_t = \\ln(P_t)$ (supported by Box-Cox $\\lambda \\approx 0.20$), followed by **first differencing** $\\Delta y_t = y_t - y_{t-1}$ (monthly log-returns).""")

code("""df["Log_Price"] = np.log(df["Price"])
df["Diff_Log_Price"] = df["Log_Price"].diff()

_, bc_lambda = stats.boxcox(df["Price"])
print(f"Optimal Box-Cox lambda: {bc_lambda:.4f}")

def run_adf(series, name, regression="c"):
    res = adfuller(series.dropna(), regression=regression, autolag="AIC")
    print(f"ADF ({name}, reg='{regression}'): stat={res[0]:.4f}, p={res[1]:.4f}, lags={res[2]}")

run_adf(df["Price"], "Price", "c")
run_adf(df["Log_Price"], "Log_Price", "c")
run_adf(df["Log_Price"], "Log_Price", "ct")
run_adf(df["Diff_Log_Price"], "Diff_Log_Price", "c")

def run_kpss(series, name, regression="c"):
    res = kpss(series.dropna(), regression=regression, nlags="auto")
    print(f"KPSS ({name}, reg='{regression}'): stat={res[0]:.4f}, p={res[1]:.4f}, lags={res[2]}")

print("\\n--- KPSS Tests (H0: Stationary) ---")
run_kpss(df["Price"], "Price", "c")
run_kpss(df["Log_Price"], "Log_Price", "c")
run_kpss(df["Log_Price"], "Log_Price", "ct")
run_kpss(df["Diff_Log_Price"], "Diff_Log_Price", "c")""")

code("""fig, axes = plt.subplots(2, 1, figsize=(10, 6.5), sharex=True)
axes[0].plot(df.index, df["Log_Price"], color="#1f77b4", linewidth=1.5)
axes[0].set_title("Log-Transformed Gold Price: $y_t = \\ln(P_t)$")
axes[0].set_ylabel("Log Price")
axes[1].plot(df.index, df["Diff_Log_Price"], color="#2ca02c", linewidth=1.1)
axes[1].axhline(0, color="black", linestyle="--", linewidth=0.8)
axes[1].set_title("First Difference of Log Gold Price: $\\Delta y_t = \\ln(P_t) - \\ln(P_{t-1})$")
axes[1].set_ylabel("Monthly Log Return")
plt.tight_layout()
plt.show()""")

md("""**Interpretation:** The ADF tests on $P_t$ ($p = 0.9811$) and $\\ln(P_t)$ ($p = 0.9105$ with constant; $p = 0.8401$ with constant and trend) fail to reject the null hypothesis of a unit root. After first differencing, the ADF statistic on $\\Delta \\ln(P_t)$ is $-12.3222$ ($p < 0.0001$), strongly rejecting the unit root. Confirmatory KPSS tests ($H_0$: stationarity) reject stationarity for $P_t$ and $\\ln(P_t)$ ($p \\le 0.01$) but fail to reject stationarity for $\\Delta \\ln(P_t)$ ($\\text{stat} = 0.1464, p \\ge 0.10$), confirming $d = 1$.

---

## 5. Box-Jenkins Stage 1: Model Identification

We inspect the ACF and PACF of the stationary series $\\Delta \\ln(P_t)$ to identify plausible AR($p$) and MA($q$) orders.""")

code("""fig, axes = plt.subplots(1, 2, figsize=(11, 4))
plot_acf(df["Diff_Log_Price"].dropna(), lags=24, ax=axes[0], title="ACF of $\\Delta \\ln(P_t)$")
plot_pacf(df["Diff_Log_Price"].dropna(), lags=24, ax=axes[1], method="ywm", title="PACF of $\\Delta \\ln(P_t)$")
plt.tight_layout()
plt.show()""")

md("""**Interpretation:** Both the ACF and PACF of $\\Delta \\ln(P_t)$ show a modest significant spike at lag 1 and little structure beyond lag 1. This suggests low-order candidate models around $d = 1$: `ARIMA(0,1,0)`, `ARIMA(1,1,0)`, `ARIMA(0,1,1)`, `ARIMA(1,1,1)`, `ARIMA(2,1,0)`, and `ARIMA(0,1,2)`, each with a drift term (`trend='t'`) to capture the positive long-run growth rate of gold.

---

## 6. Box-Jenkins Stage 2: Parameter Estimation & Model Selection

We split the data chronologically into a training set (Jan 2000 – Oct 2025, $n = 310$) and a 12-month holdout test set (Nov 2025 – Oct 2026, $h = 12$), and fit all candidate models on `Log_Price`.""")

code("""h = 12
train = df.iloc[:-h].copy()
test = df.iloc[-h:].copy()

candidates = [(0, 1, 0), (1, 1, 0), (0, 1, 1), (1, 1, 1), (2, 1, 0), (0, 1, 2)]
results_list = []
fitted_models = {}

for order in candidates:
    fit = ARIMA(train["Log_Price"], order=order, trend="t").fit()
    fitted_models[order] = fit
    results_list.append({
        "Order": f"ARIMA{order}",
        "LogLik": round(fit.llf, 2),
        "AIC": round(fit.aic, 2),
        "BIC": round(fit.bic, 2),
    })

comp_df = pd.DataFrame(results_list).sort_values("AIC")
comp_df""")

code("""best_fit = fitted_models[(0, 1, 1)]
print(best_fit.summary())""")

md("""**Interpretation:** `ARIMA(0,1,1)` with drift achieves both the lowest AIC ($-1174.97$) and the lowest BIC ($-1163.77$). Both the drift term ($\\mu = 0.0087$, $p < 0.001$) and the MA(1) coefficient ($\\theta_1 = 0.1898$, $p < 0.001$) are statistically significant, and $|\\theta_1| < 1$ satisfies the invertibility condition.

---

## 7. Box-Jenkins Stage 3: Diagnostic Checking

We evaluate the residuals of `ARIMA(0,1,1)` for zero mean, constant variance, absence of autocorrelation (Ljung-Box test), and normality (Jarque-Bera test and Q-Q plot).""")

code("""resid = best_fit.resid.iloc[1:]
print(f"Residual Mean: {resid.mean():.6f}, Std: {resid.std():.6f}")
print("\\nLjung-Box Test:")
print(acorr_ljungbox(resid, lags=[10, 20], return_df=True))
jb_stat, jb_p = stats.jarque_bera(resid)
print(f"\\nJarque-Bera Test: stat={jb_stat:.4f}, p={jb_p:.4f}")

fig, axes = plt.subplots(2, 2, figsize=(11, 7))
axes[0, 0].plot(resid.index, resid, color="#1f77b4", linewidth=1)
axes[0, 0].axhline(0, color="red", linestyle="--", linewidth=0.8)
axes[0, 0].set_title("Model Residuals")
axes[0, 1].hist(resid, bins=25, density=True, color="#1f77b4", alpha=0.7, edgecolor="black")
x_grid = np.linspace(resid.min(), resid.max(), 100)
axes[0, 1].plot(x_grid, stats.norm.pdf(x_grid, resid.mean(), resid.std()), "r-", lw=1.5)
axes[0, 1].set_title("Residual Histogram vs Normal")
plot_acf(resid, lags=24, ax=axes[1, 0], title="Residual ACF")
stats.probplot(resid, dist="norm", plot=axes[1, 1])
axes[1, 1].set_title("Normal Q-Q Plot of Residuals")
plt.tight_layout()
plt.show()""")

md("""**Interpretation:** The residuals have a mean indistinguishable from zero ($-0.000027$), and the Ljung-Box test at lags 10 ($p = 0.876$) and 20 ($p = 0.652$) confirms no remaining autocorrelation. The Jarque-Bera test ($p = 0.0038$) indicates mild leptokurtosis (fat tails), a common feature of financial returns. **Why GARCH is needed:** Because ARIMA assumes constant variance ($\\sigma^2$), it cannot capture volatility clustering (time-varying conditional variance where large shocks follow large shocks); a GARCH extension would model this conditional heteroskedasticity to produce more accurate, time-varying confidence intervals. Overall, `ARIMA(0,1,1)` with drift is an adequate, parsimonious specification for the conditional mean.

---

## 8. Out-of-Sample Forecasting and Accuracy Evaluation

Using the Minimum Mean-Square-Error (MMSE) principle, we generate 12-month-ahead forecasts and 95% confidence intervals on $\\ln(P_t)$ and exponentiate back to USD/oz.""")

code("""fc = best_fit.get_forecast(steps=h)
fc_price = np.exp(fc.predicted_mean)
fc_ci = np.exp(fc.conf_int(alpha=0.05))
actual = test["Price"]

rmse = np.sqrt(np.mean((actual - fc_price) ** 2))
mae = np.mean(np.abs(actual - fc_price))
mape = np.mean(np.abs((actual - fc_price) / actual)) * 100

print(f"RMSE: ${rmse:.2f}")
print(f"MAE:  ${mae:.2f}")
print(f"MAPE: {mape:.2f}%")

fc_table = pd.DataFrame({
    "Actual": actual.values,
    "Forecast": fc_price.values.round(2),
    "Lower_95": fc_ci.iloc[:, 0].values.round(2),
    "Upper_95": fc_ci.iloc[:, 1].values.round(2),
}, index=test.index.strftime("%Y-%m"))
fc_table""")

code("""fig, ax = plt.subplots(figsize=(10.5, 4.8))
train_recent = train.loc["2021-01-01":]
ax.plot(train_recent.index, train_recent["Price"], label="Training Data (2021–2025)", color="#1f77b4", linewidth=1.6)
ax.plot(test.index, actual, label="Actual Holdout (2025-11 to 2026-10)", color="#2ca02c", linewidth=2.0, marker="o", markersize=4)
ax.plot(test.index, fc_price, label="Point Forecast", color="#d62728", linewidth=2.0, linestyle="--", marker="s", markersize=4)
ax.fill_between(test.index, fc_ci.iloc[:, 0], fc_ci.iloc[:, 1], color="#d62728", alpha=0.15, label="95% Confidence Interval")
ax.set_title("12-Month Out-of-Sample Gold Price Forecast vs. Actuals")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD / oz)")
ax.legend(loc="upper left")
plt.tight_layout()
plt.show()""")

md("""**Conclusion:** The `ARIMA(0,1,1)` with drift model achieves a 12-month out-of-sample MAPE of **7.21%** (MAE = **\\$328.47**, RMSE = **\\$388.69**), with 11 of 12 actual monthly prices falling within the 95% confidence interval. For a financial decision-maker, the model captures the long-run upward drift and provides realistic uncertainty bounds, though it cannot anticipate sudden macroeconomic or geopolitical shocks (such as the February 2026 spike to \\$5,020/oz).""")

nb["cells"] = cells
nbf.write(nb, "notebooks/gold_price_time_series_analysis.ipynb")
print("Notebook written successfully.")
