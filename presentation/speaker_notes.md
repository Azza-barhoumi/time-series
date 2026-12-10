# Speaker Notes: Monthly Gold Price Time Series Presentation

## Slide 1: Title Slide

Good morning/afternoon. I am Azza Barhoumi. This study uses the Box-Jenkins ARIMA method to model monthly gold prices from January 2000 to October 2026. The main question is whether a simple univariate model can provide useful 12-month forecasts and confidence intervals. I will also be clear about what it cannot capture, especially external shocks and changing volatility.

## Slide 2: Economic Context & Research Question

Gold matters because it is a safe-haven asset, an inflation hedge, and a central-bank reserve. Forecasts can therefore support portfolio, treasury, and hedging decisions. Monthly data provide 322 observations—enough for estimation—while reducing the noise found in daily prices; quarterly data would provide too few observations. The dataset has no missing values, no duplicate dates, and a regular monthly frequency. The split is chronological: 310 observations through October 2025 for training and the next 12 for testing. This matches the 12-month research horizon and prevents look-ahead bias.

Defense cue: in time series, the test period should match the forecast horizon, so an automatic 80/20 split is not necessary.

## Slide 3: Analytical Roadmap

The analysis follows the Box-Jenkins cycle. We first explore trend, variance, and seasonality; then transform the data to obtain stationarity. ACF and PACF suggest candidate models, which are estimated and compared using AIC and BIC. Residual diagnostics then test whether the model is adequate, and the final model is evaluated on unseen data. If residual autocorrelation remained, we would return to identification. The key principle is parsimony: add complexity only when the evidence supports it.

## Slide 4: Exploratory Data Analysis

The series rises from about $260 to a maximum of $5,020, and fluctuations become larger as the price level rises. This suggests a stochastic trend and non-constant variance. The log transformation stabilizes proportional variation and makes the first difference approximately a monthly return. Logging does not remove the trend by itself, so first differencing is still needed for stationarity. The graph describes the pattern; it does not explain the economic causes of each movement.

## Slide 5: Component Analysis

Multiplicative decomposition is suitable because any seasonal effect would change with the price level. The seasonal factor stays within about ±1% of 1.00, which is very small compared with the trend and irregular movements. Although gold demand can have calendar effects, they are not meaningful in this monthly sample. Adding seasonal ARIMA terms would therefore increase complexity without strong evidence. SARIMA could be checked as a robustness test, but it is not justified as the main model.

## Slide 6: Stationarity & Transformations

ARIMA requires the differenced series, rather than the original price level, to be stationary. The log transformation addresses changing variance, and the Box-Cox estimate of 0.20 supports a transformation close to logs. ADF and KPSS are complementary: ADF has a unit-root null, while KPSS has a stationarity null. In the table, c means intercept only, and ct means intercept plus trend. Log price remains non-stationary even with a trend, so the trend is stochastic. After one log difference, ADF rejects the unit root and KPSS does not reject stationarity. This confirms d = 1. Differencing again could over-difference the series and create artificial negative autocorrelation.

Defense cue: Δln(P_t) is the monthly log return. We model returns and then cumulate forecasts back to price levels.

## Slide 7: Model Identification

Both the ACF and PACF of log returns show a lag-one spike and little structure afterward. This creates a normal identification ambiguity: the ACF suggests MA(1), while the PACF suggests AR(1). Correlograms only suggest candidates; they do not make the final choice. We therefore compare low-order ARIMA models, including ARIMA(1,1,0), ARIMA(0,1,1), and a random walk with drift. Drift is included because average log growth is positive, but its significance is still tested during estimation.

## Slide 8: Parameter Estimation

The models are estimated by maximum likelihood using the 310 training observations. ARIMA(0,1,1) with drift has the lowest AIC and BIC. ARIMA(1,1,0) is close, but both criteria favor the MA model. ARIMA(0,1,2) has a slightly higher log-likelihood, yet its extra parameter is penalized. The random walk with drift also has worse AIC and BIC, although an out-of-sample benchmark would still strengthen the comparison.

The equation is Δln(P_t) = 0.0087 + ε_t + 0.1898ε_(t−1). Drift is the constant in this differenced equation. It implies average log growth of about 0.87% per month—10.4% by simple annualization, or about 11.0% compounded. Without drift, the long-horizon log forecast eventually becomes flat; with drift, it continues upward. The positive MA coefficient means part of a shock carries into the next month. Since |0.1898| is below 1, the MA process is invertible and has a unique representation.

## Slide 9: Diagnostic Checking

A good mean model should leave residuals close to white noise. The residual mean is almost zero, and Ljung-Box p-values of 0.876 at lag 10 and 0.652 at lag 20 show no remaining serial correlation. Jarque-Bera rejects normality because the residuals have mild fat tails. This does not invalidate the mean model, but normal confidence intervals may understate extreme risk.

ARIMA models the conditional mean, whereas GARCH models changing conditional variance and volatility clustering. Fat tails motivate a GARCH or Student-t extension, but they do not prove volatility clustering; an ARCH-LM test or squared-residual ACF should confirm it. I would revise the ARIMA model if residual correlation, bias, or persistent forecast errors remained.

## Slide 10: Forecasting Methodology

The MMSE forecast is the expected future value based on information available today, chosen to minimize expected squared error. Forecasts are produced in log space and then converted back to dollars per ounce. One technical caveat is that exp of a log forecast is the median in levels, not exactly the mean. A horizon-specific bias correction could refine the level forecasts.

Because this is an integrated model, forecast uncertainty accumulates over time, so the 95% confidence interval widens with the horizon. The 12-month horizon matches the business question; much longer forecasts would mainly be trend extrapolation with very wide intervals.

## Slide 11: Forecast Evaluation

The three accuracy measures give different views. RMSE of $388.69 gives more weight to large errors, MAE of $328.47 shows the typical dollar error, and MAPE of 7.21% is easy to interpret as a percentage. This single-digit MAPE is a useful baseline, but superiority cannot be claimed without a benchmark. Eleven of twelve actual prices fall inside the 95% interval. With only 12 test observations, 91.7% coverage is too small a sample for a firm calibration conclusion. The only miss, February 2026, is slight: $5,020 versus an upper bound of $5,007.34.

Defense cue: future work should compare against a naive random walk with drift, use a Diebold-Mariano test, and evaluate several rolling forecast origins.

## Slide 12: Economic Interpretation

Economically, the model describes gold as a trending asset with modest one-month shock persistence, rather than a strongly mean-reverting asset. The drift is a historical average, not a guaranteed return or a causal effect. For treasury planning, the point forecast can support budgeting, while the confidence interval is more useful for stress testing and hedging. The model also assumes a stable drift; a structural-break test would be needed to compare periods such as pre- and post-2020.

## Slide 13: Limitations & Future Work

The main limitations are straightforward. The model is univariate, so interest rates, the dollar, inflation expectations, and geopolitical events enter only as unexpected shocks. A single 12-month holdout is only one experiment, no out-of-sample naive benchmark is included, and fat tails may affect interval accuracy. Direct back-transformation from logs also creates a small mean-forecast bias.

Useful extensions are rolling-window evaluation, a random-walk benchmark with a Diebold-Mariano test, GARCH with possibly Student-t errors, ARIMAX or VAR using macroeconomic variables, and structural-break tests. These additions would strengthen the analysis, but the current model remains an appropriate and transparent Box-Jenkins baseline for this course.

## Slide 14: Conclusion

The answer to the research question is qualified but positive. ARIMA(0,1,1) with drift is a simple, reproducible 12-month baseline. The transformed series is stationary, AIC and BIC select the model, residuals show no remaining linear autocorrelation, and holdout MAPE is 7.21%, with 11 of 12 observations inside the interval. This does not prove that ARIMA beats a naive benchmark. Its main strengths are transparency, diagnostic adequacy, and clear uncertainty estimates. GARCH or ARIMAX should be added only if they provide measurable improvement. Thank you; I welcome your questions.
