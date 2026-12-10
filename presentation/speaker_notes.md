# Speaker Notes: Monthly Gold Price Time Series Presentation

## Slide 1: Title Slide

Good morning/afternoon. I am Azza Barhoumi, and this study models and forecasts monthly gold prices from January 2000 to October 2026 using the Box-Jenkins ARIMA framework. The central question is whether a transparent univariate model can provide useful 12-month point forecasts and uncertainty intervals. I will separate what the model does well—capturing the conditional mean—from what it cannot do, such as anticipating geopolitical shocks or fully modeling changing volatility.

## Slide 2: Economic Context & Research Question

Gold is economically relevant because it functions as a safe-haven asset, an inflation hedge, and a central-bank reserve. Its forecast therefore matters for portfolio allocation, treasury planning, and hedging. Monthly frequency is a deliberate compromise: 322 observations are enough for estimation and diagnostics, while monthly aggregation reduces daily market microstructure noise; quarterly data would leave only about 106 observations. Data quality checks found no missing values, no duplicate dates, and a regular monthly-start frequency. The final 12 months are held out because the research question specifies a 12-month horizon. The split is chronological—310 training observations through October 2025 and 12 unseen observations afterward—so there is no look-ahead bias.

Defense cue: an 80/20 split is not automatically preferable in time series; the test length should match the operational forecast horizon.

## Slide 3: Analytical Roadmap

The analysis follows the Box-Jenkins cycle rather than selecting a model in one step. First, exploratory analysis reveals trend, changing variance, and possible seasonality. Second, we transform the series so that the modeled component is stationary. Third, ACF and PACF patterns suggest a small set of candidate orders. Fourth, maximum-likelihood estimation, AIC/BIC, and residual diagnostics determine whether a candidate is adequate. Finally, forecasts are evaluated only on unseen data. This process is iterative: if residuals retained serial correlation, we would return to identification rather than accept the model. The guiding principle is parsimony—add complexity only when the data justify it.

## Slide 4: Exploratory Data Analysis

The raw series rises from roughly $260 per ounce to a maximum of $5,020, and the size of the fluctuations increases with the level. This indicates both a stochastic trend and level-dependent variance. The logarithm is therefore used mainly to stabilize proportional variability and make first differences interpretable as approximate monthly returns. Logging alone does not remove the trend, so it is not presented as the stationarity solution; differencing is still required. These plots are descriptive rather than causal: they show the statistical features the model must handle, but they do not explain why gold moved.

## Slide 5: Component Analysis

A multiplicative decomposition is appropriate because any seasonal movement would be proportional to the price level. The estimated seasonal factor stays within about ±1% of 1.00, which is small relative to the trend and irregular variation. Gold may have calendar-related demand around holidays or jewelry seasons, but those effects are not material in this aggregate monthly sample. Forcing seasonal AR or MA terms would add parameters without clear evidence and could overfit. A SARIMA model could be tested as a robustness check, but the principle of parsimony supports the non-seasonal ARIMA specification used here.

## Slide 6: Stationarity & Transformations

ARIMA requires the differenced series—not necessarily the original price level—to have a stable mean, variance, and autocovariance structure. The log transformation addresses scale-dependent variance; the Box-Cox estimate λ = 0.20 is close enough to the log region to support this interpretable choice. ADF and KPSS are used together because their null hypotheses are complementary: ADF tests a unit root, whereas KPSS tests stationarity. The rows marked c include an intercept; ct includes an intercept and deterministic trend. Even with ct, log price remains non-stationary, indicating a stochastic rather than merely deterministic trend. After one log difference, ADF rejects the unit root and KPSS fails to reject stationarity. Thus d = 1 is sufficient. A second difference would risk over-differencing, creating artificial negative autocorrelation and discarding useful information.

Defense cue: Δln(P_t) is the monthly log return, so modeling differenced log prices is equivalent to modeling returns and then cumulating forecasts back to the price level.

## Slide 7: Model Identification

The ACF and PACF of Δln(P_t) both show a modest lag-one spike and little structure afterward. This is a genuine identification ambiguity: an ACF lag-one cutoff suggests MA(1), while a PACF lag-one cutoff suggests AR(1). Correlograms therefore generate candidates; they do not make the final selection. We compare ARIMA(1,1,0), ARIMA(0,1,1), a random walk with drift, and a few nearby low-order combinations. Higher orders are avoided because there is no persistent high-lag structure. Drift is included because the differenced log series has a positive mean; its statistical significance is then checked during estimation rather than assumed.

## Slide 8: Parameter Estimation

All candidates are estimated by maximum likelihood on the 310-month training sample. ARIMA(0,1,1) with drift has the lowest AIC and BIC. The difference from ARIMA(1,1,0) is modest, but both criteria favor the MA model, both models are equally parsimonious, and the chosen model passes diagnostics. ARIMA(0,1,2) has a slightly higher log-likelihood, 590.81, but loses after its extra parameter is penalized. The random walk with drift was also tested and performs worse on AIC and BIC; however, that in-sample comparison does not replace an out-of-sample benchmark. Log-likelihood alone is insufficient because it tends to improve when parameters are added; AIC and BIC balance fit against complexity.

The estimated equation is Δln(P_t) = 0.0087 + ε_t + 0.1898ε_(t−1). Drift is the constant in the differenced equation: expected log price grows by about 0.87% per month—about 10.4% by simple annualization, or roughly 11.0% compounded. Without drift, forecast increments eventually become zero and the long-horizon log forecast flattens; with drift, it rises linearly in logs. The positive MA coefficient means approximately 19% of a shock carries into the next month. Since |0.1898| < 1, the MA component is invertible and has a unique recoverable representation.

## Slide 9: Diagnostic Checking

A satisfactory conditional-mean model should leave residuals that resemble white noise. Their mean is essentially zero, and Ljung-Box p-values of 0.876 at lag 10 and 0.652 at lag 20 mean we fail to reject joint absence of autocorrelation. This supports the ARIMA specification for the linear mean. Jarque-Bera rejects normality, however, because the residuals have mild fat tails. That does not invalidate the mean equation, but it warns that normal-theory confidence intervals may understate tail risk.

ARIMA and GARCH answer different questions: ARIMA models the conditional mean, while GARCH models time-varying conditional variance and volatility clustering. Fat tails motivate a GARCH or Student-t extension, but they do not by themselves prove clustering; an ARCH-LM test or the ACF of squared residuals should confirm it. I would reject or revise this ARIMA model if residual autocorrelation, systematic bias, or persistent holdout errors remained.

## Slide 10: Forecasting Methodology

The MMSE forecast is the conditional expectation given all information available at the forecast origin—the prediction that minimizes expected squared error. Forecasts are generated in log space because that is where variance is more stable, then converted back to dollars per ounce. A technical caveat is that exp of a log forecast is the median in levels under lognormal errors, not exactly the mean; a fully mean-unbiased level forecast would use a horizon-specific correction based on forecast-error variance. This is a small but valid refinement for future work.

The integrated component causes uncertainty to accumulate across horizons, so the 95% interval widens rather than remaining constant. The 12-month horizon matches the business question and the untouched holdout. Beyond roughly 12–24 months, this univariate model increasingly becomes trend extrapolation with very wide uncertainty bands.

## Slide 11: Forecast Evaluation

The holdout results summarize different dimensions of error. RMSE, $388.69, gives extra weight to large misses; MAE, $328.47, is the typical absolute dollar error; and MAPE, 7.21%, expresses error relative to price and is easy for decision-makers to interpret. A single-digit MAPE is a useful baseline for a volatile asset, but it should not be called superior without a benchmark. Eleven of twelve actual prices fall within the 95% interval. With only 12 observations, 91.7% observed coverage is too small a sample to judge calibration precisely. The only miss—February 2026 at $5,020 versus a $5,007.34 upper bound—is slight and consistent with the fat-tail warning.

Defense cue: the main evaluation gap is the absence of a naive random-walk-with-drift benchmark and a Diebold-Mariano comparison. A stronger design would also use rolling or expanding forecast origins rather than one holdout window.

## Slide 12: Economic Interpretation

Economically, the model describes gold over this sample as a trending asset with modest one-month shock persistence, not as a strongly mean-reverting asset. The drift is a historical average, not a guaranteed return or a causal effect. For treasury planning, the point forecast offers a budgeting baseline, while the widening interval is more important for stress testing and hedging decisions. Decision-makers should therefore use the forecast as a risk envelope rather than a precise price target. The interpretation also assumes that the long-run drift is stable; a structural-break test would be needed to assess whether pre- and post-2020 regimes share the same trend.

## Slide 13: Limitations & Future Work

The model has four important limitations. First, it is univariate, so interest-rate surprises, dollar movements, inflation expectations, and geopolitical events appear only as unpredictable shocks. Second, one 12-month holdout is a single experiment. Third, the study does not yet compare forecast accuracy against a naive random walk with drift. Fourth, fat tails and direct log back-transformation can affect interval and mean-forecast calibration.

The natural extensions follow directly: use rolling or expanding-window evaluation; compare against a naive benchmark with a Diebold-Mariano test; combine the mean equation with GARCH and possibly Student-t innovations; add real yields, DXY, and inflation expectations through ARIMAX or VAR; and test structural breaks. These are refinements to a transparent baseline, not reasons to discard it. The present scope is intentionally aligned with the course's Box-Jenkins framework.

## Slide 14: Conclusion

The qualified answer to the research question is yes: ARIMA(0,1,1) with drift provides a parsimonious and reproducible 12-month baseline. Log transformation and first differencing produce stationarity; AIC and BIC select the model; Ljung-Box tests show that its residuals contain no detectable linear autocorrelation; and the holdout MAPE is 7.21% with 11 of 12 observations inside the interval. The result should not be interpreted as an oracle or as proof that ARIMA beats a naive benchmark. Its value is transparency, diagnostic adequacy, and honest uncertainty quantification. More complex models—GARCH for variance and ARIMAX for macroeconomic drivers—should be added only when they deliver demonstrable improvement. Thank you; I welcome your questions.
