# Speaker Notes: Monthly Gold Price Time Series Presentation

## Slide 1: Title Slide

Welcome to this presentation on modeling and forecasting monthly gold prices from January 2000 to October 2026 using the Box-Jenkins ARIMA methodology.

## Slide 2: Economic Context & Research Question

We begin with the economic motivation. Gold is a key hedging and reserve asset. Using 322 monthly observations from 2000 to 2026, we ask whether a univariate ARIMA model can forecast 12 months ahead with decision-relevant accuracy.

## Slide 3: Analytical Roadmap

This roadmap outlines our five-stage workflow, strictly following the Box-Jenkins cycle taught in the course.

## Slide 4: Exploratory Data Analysis

The raw series shows a strong upward trend and heteroskedasticity—price swings are much larger at $4,000/oz than at $300/oz. This directly motivates a variance-stabilizing log transformation.

## Slide 5: Component Analysis

Multiplicative decomposition shows that the seasonal factor is tiny (±1%). Respecting the principle of parsimony, we do not force a seasonal SARIMA model onto the data.

## Slide 6: Stationarity & Transformations

ADF tests confirm that both Price and Log Price have unit roots. After first differencing, the ADF statistic drops to -12.32 (p < 0.0001), confirming d = 1.

## Slide 7: Model Identification

Inspecting the ACF and PACF of monthly log-returns reveals a single significant spike at lag 1, leading us to test low-order AR, MA, and ARMA candidates with d = 1 and drift.

## Slide 8: Parameter Estimation

Fitting all six candidates on the 310-month training set, ARIMA(0,1,1) with drift wins on both AIC and BIC, with both parameters statistically significant at p < 0.001.

## Slide 9: Diagnostic Checking

Residual diagnostics confirm no remaining autocorrelation via Ljung-Box tests at lags 10 and 20. The Jarque-Bera test shows mild leptokurtosis, which is typical for financial return series.

## Slide 10: Forecasting Methodology

We generate 12-month-ahead MMSE forecasts on log-prices and exponentiate back to USD/oz, evaluating against the 12-month holdout sample.

## Slide 11: Forecast Evaluation

Our 12-month out-of-sample forecast achieves a 7.21% MAPE, with 11 of 12 actual observations falling inside the 95% confidence intervals.

## Slide 12: Economic Interpretation

Translating our statistical results into finance: the model captures gold's ~10.4% annualized drift and one-month shock persistence, offering a practical baseline and risk envelope.

## Slide 13: Limitations & Future Work

We honestly acknowledge two key limitations: univariate ARIMA omits exogenous macro drivers, and mild fat tails suggest GARCH extensions could refine interval forecasts.

## Slide 14: Conclusion

In conclusion, the Box-Jenkins methodology successfully models monthly gold prices, providing an accurate, transparent, and well-calibrated 12-month forecast.
