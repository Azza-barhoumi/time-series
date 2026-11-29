import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from statsmodels.tsa.stattools import adfuller, kpss, acf, pacf
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox

warnings.filterwarnings("ignore")
np.random.seed(42)

os.makedirs("figures", exist_ok=True)
plt.rcParams.update({
    "figure.figsize": (10, 4.5),
    "axes.grid": True,
    "grid.alpha": 0.3,
    "font.size": 11,
})

# 1. Load and filter dataset (2000-01 to 2026-10)
df = pd.read_csv("data/gold_prices_monthly.csv")
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)
df = df[df["Date"] >= "2000-01-01"].copy()
df = df.set_index("Date")
df.index.freq = "MS"

print(f"Sample period: {df.index.min().strftime('%Y-%m')} to {df.index.max().strftime('%Y-%m')}")
print(f"Total observations: {len(df)}")
print(f"Missing values: {df['Price'].isna().sum()}")
print(f"Duplicate dates: {df.index.duplicated().sum()}")
print("\nDescriptive Statistics (Price in USD/oz):")
print(df["Price"].describe())
print(f"Skewness: {df['Price'].skew():.4f}, Kurtosis: {df['Price'].kurtosis():.4f}")

# 2. EDA Plots
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(df.index, df["Price"], color="#b8860b", linewidth=1.6)
ax.set_title("Monthly Gold Price (USD per Troy Ounce), Jan 2000 – Oct 2026")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD / oz)")
plt.tight_layout()
plt.savefig("figures/01_gold_price_series.png", dpi=300)
plt.close()

# Decomposition (multiplicative)
decomp = seasonal_decompose(df["Price"], model="multiplicative", period=12)
fig = decomp.plot()
fig.set_size_inches(10, 7)
plt.tight_layout()
plt.savefig("figures/02_decomposition.png", dpi=300)
plt.close()

# ACF & PACF of original series
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
plot_acf(df["Price"], lags=36, ax=axes[0], title="ACF of Original Gold Price ($P_t$)")
plot_pacf(df["Price"], lags=36, ax=axes[1], method="ywm", title="PACF of Original Gold Price ($P_t$)")
plt.tight_layout()
plt.savefig("figures/03_acf_pacf_original.png", dpi=300)
plt.close()

# 3. Transformations & Stationarity
df["Log_Price"] = np.log(df["Price"])
df["Diff_Log_Price"] = df["Log_Price"].diff()

_, bc_lambda = stats.boxcox(df["Price"])
print(f"\nOptimal Box-Cox lambda: {bc_lambda:.4f}")

def run_adf(series, name, regression="c"):
    res = adfuller(series.dropna(), regression=regression, autolag="AIC")
    print(f"ADF ({name}, reg='{regression}'): stat={res[0]:.4f}, p={res[1]:.4f}, lags={res[2]}, nobs={res[3]}")
    return res

print("\n--- ADF Stationarity Tests ---")
run_adf(df["Price"], "Price", "c")
run_adf(df["Price"], "Price", "ct")
run_adf(df["Log_Price"], "Log_Price", "c")
run_adf(df["Log_Price"], "Log_Price", "ct")
run_adf(df["Diff_Log_Price"], "Diff_Log_Price", "c")

def run_kpss(series, name, regression="c"):
    res = kpss(series.dropna(), regression=regression, nlags="auto")
    print(f"KPSS ({name}, reg='{regression}'): stat={res[0]:.4f}, p={res[1]:.4f}, lags={res[2]}")
    return res

print("\n--- KPSS Stationarity Tests ---")
run_kpss(df["Price"], "Price", "c")
run_kpss(df["Log_Price"], "Log_Price", "c")
run_kpss(df["Log_Price"], "Log_Price", "ct")
run_kpss(df["Diff_Log_Price"], "Diff_Log_Price", "c")

fig, axes = plt.subplots(2, 1, figsize=(10, 6.5), sharex=True)
axes[0].plot(df.index, df["Log_Price"], color="#1f77b4", linewidth=1.5)
axes[0].set_title("Log-Transformed Gold Price: $y_t = \\ln(P_t)$")
axes[0].set_ylabel("Log Price")
axes[1].plot(df.index, df["Diff_Log_Price"], color="#2ca02c", linewidth=1.1)
axes[1].axhline(0, color="black", linestyle="--", linewidth=0.8)
axes[1].set_title("First Difference of Log Gold Price: $\\Delta y_t = \\ln(P_t) - \\ln(P_{t-1})$")
axes[1].set_ylabel("Monthly Log Return")
plt.tight_layout()
plt.savefig("figures/04_log_and_diff_series.png", dpi=300)
plt.close()

# ACF & PACF of stationary series
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
plot_acf(df["Diff_Log_Price"].dropna(), lags=24, ax=axes[0], title="ACF of $\\Delta \\ln(P_t)$")
plot_pacf(df["Diff_Log_Price"].dropna(), lags=24, ax=axes[1], method="ywm", title="PACF of $\\Delta \\ln(P_t)$")
plt.tight_layout()
plt.savefig("figures/05_acf_pacf_diff.png", dpi=300)
plt.close()

# 4. Train/Test Split (12-month holdout: 2025-11 to 2026-10)
h = 12
train = df.iloc[:-h].copy()
test = df.iloc[-h:].copy()
print(f"\nTrain: {train.index.min().strftime('%Y-%m')} to {train.index.max().strftime('%Y-%m')} (n={len(train)})")
print(f"Test:  {test.index.min().strftime('%Y-%m')} to {test.index.max().strftime('%Y-%m')} (n={len(test)})")

# 5. Candidate ARIMA Models on Log_Price
candidates = [
    (0, 1, 0),
    (1, 1, 0),
    (0, 1, 1),
    (1, 1, 1),
    (2, 1, 0),
    (0, 1, 2),
]

print("\n--- Candidate ARIMA Models (with trend='t' for drift in I(1)) ---")
results_list = []
fitted_models = {}
for order in candidates:
    model = ARIMA(train["Log_Price"], order=order, trend="t")
    fit = model.fit()
    fitted_models[order] = fit
    results_list.append({
        "Order": f"ARIMA{order}",
        "LogLik": fit.llf,
        "AIC": fit.aic,
        "BIC": fit.bic,
    })

comp_df = pd.DataFrame(results_list).sort_values("AIC")
print(comp_df.to_string(index=False))

# Select best parsimonious model by AIC/BIC
best_order = (0, 1, 0)
best_aic = comp_df.iloc[0]["AIC"]
print(f"\nLowest AIC model: {comp_df.iloc[0]['Order']} (AIC={best_aic:.2f})")
# Print summary of top 2 models
for order in [(0, 1, 0), (1, 1, 0), (0, 1, 1)]:
    print(f"\n--- Summary for ARIMA{order} ---")
    print(fitted_models[order].summary().tables[1])

# Use lowest AIC model
best_fit = fitted_models[eval(comp_df.iloc[0]["Order"].replace("ARIMA", ""))]

# 6. Diagnostic Checking on best_fit
resid = best_fit.resid.iloc[1:]  # drop first diff artifact
print(f"\nResidual Mean: {resid.mean():.6f}, Std: {resid.std():.6f}")
lb = acorr_ljungbox(resid, lags=[10, 20], return_df=True)
print("Ljung-Box Test:")
print(lb)
jb_stat, jb_p = stats.jarque_bera(resid)
print(f"Jarque-Bera Test: stat={jb_stat:.4f}, p={jb_p:.4f}")

fig, axes = plt.subplots(2, 2, figsize=(11, 7))
axes[0, 0].plot(resid.index, resid, color="#1f77b4", linewidth=1)
axes[0, 0].axhline(0, color="red", linestyle="--", linewidth=0.8)
axes[0, 0].set_title("Standardized/Model Residuals")
axes[0, 1].hist(resid, bins=25, density=True, color="#1f77b4", alpha=0.7, edgecolor="black")
x_grid = np.linspace(resid.min(), resid.max(), 100)
axes[0, 1].plot(x_grid, stats.norm.pdf(x_grid, resid.mean(), resid.std()), "r-", lw=1.5)
axes[0, 1].set_title("Residual Histogram vs Normal")
plot_acf(resid, lags=24, ax=axes[1, 0], title="Residual ACF")
stats.probplot(resid, dist="norm", plot=axes[1, 1])
axes[1, 1].set_title("Normal Q-Q Plot of Residuals")
plt.tight_layout()
plt.savefig("figures/06_diagnostics.png", dpi=300)
plt.close()

# 7. Forecasting (12-month out-of-sample)
fc = best_fit.get_forecast(steps=h)
fc_mean_log = fc.predicted_mean
fc_ci_log = fc.conf_int(alpha=0.05)

fc_price = np.exp(fc_mean_log)
fc_lower = np.exp(fc_ci_log.iloc[:, 0])
fc_upper = np.exp(fc_ci_log.iloc[:, 1])

actual = test["Price"]
rmse = np.sqrt(np.mean((actual - fc_price) ** 2))
mae = np.mean(np.abs(actual - fc_price))
mape = np.mean(np.abs((actual - fc_price) / actual)) * 100

print(f"\n--- Out-of-Sample Forecast Accuracy (h={h} months) ---")
print(f"RMSE: ${rmse:.2f}")
print(f"MAE:  ${mae:.2f}")
print(f"MAPE: {mape:.2f}%")

fc_table = pd.DataFrame({
    "Actual": actual.values,
    "Forecast": fc_price.values,
    "Lower_95": fc_lower.values,
    "Upper_95": fc_upper.values,
    "Error": (actual.values - fc_price.values),
}, index=test.index.strftime("%Y-%m"))
print("\nForecast vs Actual:")
print(fc_table.round(2))

# Forecast Plot
fig, ax = plt.subplots(figsize=(10.5, 4.8))
train_recent = train.loc["2021-01-01":]
ax.plot(train_recent.index, train_recent["Price"], label="Training Data (2021–2025)", color="#1f77b4", linewidth=1.6)
ax.plot(test.index, actual, label="Actual Holdout (2025-11 to 2026-10)", color="#2ca02c", linewidth=2.0, marker="o", markersize=4)
ax.plot(test.index, fc_price, label="Point Forecast", color="#d62728", linewidth=2.0, linestyle="--", marker="s", markersize=4)
ax.fill_between(test.index, fc_lower, fc_upper, color="#d62728", alpha=0.15, label="95% Confidence Interval")
ax.set_title("12-Month Out-of-Sample Gold Price Forecast vs. Actuals")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD / oz)")
ax.legend(loc="upper left")
plt.tight_layout()
plt.savefig("figures/07_forecast_vs_actual.png", dpi=300)
plt.close()
