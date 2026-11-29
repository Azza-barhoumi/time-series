# Speaker Notes: Monthly Gold Price Time Series Presentation

## Slide 1: Title Slide

Welcome to this presentation on modeling and forecasting monthly gold prices from January 2000 to October 2026 using the Box-Jenkins ARIMA methodology.

## Slide 2: Economic Context & Research Question

Let's start with why gold matters. Gold is a premier safe-haven asset, an inflation hedge, and a reserve instrument for central banks. For corporate treasurers and portfolio managers, medium-term price forecasts inform hedging and asset allocation. We use 322 monthly observations from January 2000 to October 2026—focusing on the modern free-floating era—with zero missing values or duplicates. We hold out the final 12 months (Nov 2025 – Oct 2026) to rigorously test out-of-sample forecasting performance.

## Slide 3: Analytical Roadmap

This roadmap outlines our five-stage workflow, strictly following the Box-Jenkins cycle taught in the course.

## Slide 4: Exploratory Data Analysis

The raw series shows a strong upward trend and heteroskedasticity—price swings are much larger at $4,000/oz than at $300/oz. This directly motivates a variance-stabilizing log transformation.

## Slide 5: Component Analysis

Multiplicative decomposition shows that the seasonal factor is tiny (±1%). Respecting the principle of parsimony, we do not force a seasonal SARIMA model onto the data.

## Slide 6: Stationarity & Transformations

Weak stationarity requires a constant mean, constant finite variance, and an autocovariance depending only on lag k. Both ADF (null: unit root) and KPSS (null: stationary) confirm that Price and Log Price are non-stationary. After taking the natural log (supported by Box-Cox lambda = 0.20) to stabilize variance and first differencing (d = 1), ADF strongly rejects the unit root (p < 0.0001) and KPSS fails to reject stationarity (p >= 0.10). This confirmatory evidence establishes d = 1.

## Slide 7: Model Identification

Inspecting the ACF and PACF of monthly log-returns reveals a single significant spike at lag 1, leading us to test low-order AR, MA, and ARMA candidates with d = 1 and drift.

## Slide 8: Parameter Estimation

We estimate all six candidate models via Maximum Likelihood on the 310-month training sample. ARIMA(0,1,1) with drift wins on both AIC (-1174.97) and BIC (-1163.77). What does 'drift' mean? In an I(1) model, drift (mu = 0.0087) is the constant term in the differenced equation Δln(P_t) = mu + e_t + theta_1 e_{t-1}. It represents the average monthly growth rate (~0.87%/month, or ~10.4% annualized) of log gold prices. Without drift, multi-step forecasts would flatten out; with drift, they project the long-run upward trend.

## Slide 9: Diagnostic Checking

In Stage 3, we check whether the residuals behave like white noise. The residual mean is -0.000027, and Ljung-Box tests at lags 10 (p = 0.876) and 20 (p = 0.652) confirm no remaining autocorrelation. However, the Jarque-Bera test (p = 0.0038) reveals mild leptokurtosis (fat tails). Why is GARCH needed? Because ARIMA assumes constant variance (sigma^2), it cannot capture volatility clustering—where large shocks are followed by large shocks. A GARCH model would capture this time-varying conditional variance for sharper confidence intervals.

## Slide 10: Forecasting Methodology

We generate 12-month-ahead MMSE forecasts on log-prices and exponentiate back to USD/oz, evaluating against the 12-month holdout sample.

## Slide 11: Forecast Evaluation

Evaluating our 12-month out-of-sample forecasts against actual holdout prices (Nov 2025 – Oct 2026), we achieve an RMSE of $388.69, MAE of $328.47, and MAPE of 7.21%. Crucially, 11 out of 12 actual monthly prices fall inside the 95% confidence interval; only the February 2026 spike to $5,020/oz slightly exceeded the upper bound of $5,007.34/oz.

## Slide 12: Economic Interpretation

Translating our statistical results into finance: the model captures gold's ~10.4% annualized drift and one-month shock persistence, offering a practical baseline and risk envelope.

## Slide 13: Limitations & Future Work

We honestly acknowledge two key limitations: univariate ARIMA omits exogenous macro drivers, and mild fat tails suggest GARCH extensions could refine interval forecasts.

## Slide 14: Conclusion

In conclusion, the Box-Jenkins methodology successfully models monthly gold prices, providing an accurate, transparent, and well-calibrated 12-month forecast.
