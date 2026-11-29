import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

os.makedirs("presentation", exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Color Palette
NAVY = RGBColor(0x1B, 0x36, 0x5D)
GOLD = RGBColor(0xB8, 0x86, 0x0B)
SLATE = RGBColor(0x4A, 0x55, 0x68)
DARK = RGBColor(0x1A, 0x20, 0x2C)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
GREEN = RGBColor(0x2E, 0x7D, 0x32)

speaker_notes_log = []


def add_header(slide, section_tag, title_text, slide_num):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Section tag
    tb_tag = slide.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(10), Inches(0.3))
    tf_tag = tb_tag.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = section_tag.upper()
    p_tag.font.size = Pt(11)
    p_tag.font.bold = True
    p_tag.font.color.rgb = GOLD

    # Slide title
    tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.48), Inches(11.8), Inches(0.6))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = NAVY

    # Divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.12), Inches(12.133), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    line.line.fill.background()

    # Footer
    tb_foot = slide.shapes.add_textbox(Inches(0.6), Inches(7.1), Inches(10), Inches(0.3))
    p_foot = tb_foot.text_frame.paragraphs[0]
    p_foot.text = "Tunis Business School | Time Series Analysis & Forecasting — Gold Price Study (2000–2026)"
    p_foot.font.size = Pt(10)
    p_foot.font.color.rgb = SLATE

    tb_num = slide.shapes.add_textbox(Inches(12.0), Inches(7.1), Inches(0.733), Inches(0.3))
    p_num = tb_num.text_frame.paragraphs[0]
    p_num.text = str(slide_num)
    p_num.alignment = PP_ALIGN.RIGHT
    p_num.font.size = Pt(10)
    p_num.font.bold = True
    p_num.font.color.rgb = NAVY


def add_bullets(slide, left, top, width, height, items, font_size=15):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for idx, (bold_prefix, text) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        p.line_spacing = 1.15
        if bold_prefix:
            r1 = p.add_run()
            r1.text = "• " + bold_prefix + " "
            r1.font.bold = True
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = NAVY
            r2 = p.add_run()
            r2.text = text
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = DARK
        else:
            r1 = p.add_run()
            r1.text = "• " + text
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = DARK


def add_card(slide, left, top, width, height, title, body, accent=NAVY):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BG
    card.line.color.rgb = BORDER
    card.line.width = Pt(1)

    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.4), Inches(height - 0.3))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = accent
    p1.space_after = Pt(6)

    p2 = tf.add_paragraph()
    p2.text = body
    p2.font.size = Pt(13)
    p2.font.color.rgb = DARK
    p2.line_spacing = 1.15


def add_table(slide, left, top, width, height, headers, rows, font_size=12):
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table
    for c_idx, h in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 0 else LIGHT_BG
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = str(val)
            p.font.size = Pt(font_size)
            p.font.color.rgb = DARK
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 else PP_ALIGN.LEFT


def set_notes(slide, slide_num, title, notes_text):
    slide.notes_slide.notes_text_frame.text = notes_text
    speaker_notes_log.append(f"## Slide {slide_num}: {title}\n\n{notes_text}\n")


# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY
bg.line.fill.background()

accent = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.9), Inches(2.0), Inches(1.2), Inches(0.08))
accent.fill.solid()
accent.fill.fore_color.rgb = GOLD
accent.line.fill.background()

tb = s1.shapes.add_textbox(Inches(0.9), Inches(2.25), Inches(11.5), Inches(2.4))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Time Series Modeling and Forecasting of\nMonthly Gold Prices (2000–2026)"
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_after = Pt(14)

p2 = tf.add_paragraph()
p2.text = "A Box-Jenkins ARIMA Approach"
p2.font.size = Pt(22)
p2.font.color.rgb = GOLD

tb_meta = s1.shapes.add_textbox(Inches(0.9), Inches(5.3), Inches(11.5), Inches(1.4))
tf_m = tb_meta.text_frame
tf_m.word_wrap = True
pm1 = tf_m.paragraphs[0]
pm1.text = "Tunis Business School — Senior Year (Finance / Business Administration)"
pm1.font.size = Pt(16)
pm1.font.color.rgb = WHITE
pm2 = tf_m.add_paragraph()
pm2.text = "Course: Time Series Analysis and Forecasting  |  November 2026"
pm2.font.size = Pt(14)
pm2.font.color.rgb = BORDER

set_notes(s1, 1, "Title Slide",
          "Welcome to this presentation on modeling and forecasting monthly gold prices from January 2000 to October 2026 using the Box-Jenkins ARIMA methodology.")

# ==============================================================================
# SLIDE 2: PART I — ECONOMIC CONTEXT & RESEARCH QUESTION
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Part I — Introduction & Economic Context", "Why Forecast Gold Prices? Economic Relevance & Research Question", 2)

add_bullets(s2, 0.6, 1.4, 7.2, 5.2, [
    ("Economic Role:", "Gold serves as a premier safe-haven asset, inflation hedge, and central bank reserve instrument."),
    ("Business Relevance:", "Corporate treasuries and portfolio managers rely on medium-term forecasts for hedging input costs and managing risk-adjusted asset allocation."),
    ("Dataset & Scope:", "Monthly gold prices (USD/troy oz) from World Gold Council / LBMA records, filtered to the modern free-floating era: Jan 2000 – Oct 2026 (N = 322 observations)."),
    ("Train / Test Split:", "310 training observations (Jan 2000 – Oct 2025) and a 12-month out-of-sample holdout (Nov 2025 – Oct 2026).")
], font_size=15)

add_card(s2, 8.1, 1.45, 4.6, 2.5, "Research & Forecasting Question",
         "Can a univariate Box-Jenkins ARIMA model accurately forecast monthly gold prices over a 12-month horizon, and how reliable are its point forecasts and 95% confidence intervals for financial decision-making?", GOLD)

add_card(s2, 8.1, 4.25, 4.6, 2.2, "Data Quality Verified",
         "• 322 chronological monthly observations\n• 0 missing values\n• 0 duplicate timestamps\n• Consistent monthly frequency (MS)", NAVY)

set_notes(s2, 2, "Economic Context & Research Question",
          "Let's start with why gold matters. Gold is a premier safe-haven asset, an inflation hedge, and a reserve instrument for central banks. For corporate treasurers and portfolio managers, medium-term price forecasts inform hedging and asset allocation. We use 322 monthly observations from January 2000 to October 2026—focusing on the modern free-floating era—with zero missing values or duplicates. We hold out the final 12 months (Nov 2025 – Oct 2026) to rigorously test out-of-sample forecasting performance.")

# ==============================================================================
# SLIDE 3: PART I — ANALYTICAL ROADMAP
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Part I — Methodology Roadmap", "The Box-Jenkins Analytical Workflow", 3)

steps = [
    ("1. EDA", "Visualize series, check data quality, decompose trend & seasonality."),
    ("2. Stationarity", "Test unit roots (ADF), apply log transform & first differencing (d=1)."),
    ("3. Identification", "Inspect ACF & PACF of stationary series to select candidate (p, d, q)."),
    ("4. Estimation & Diagnostics", "Fit candidates via MLE, compare AIC/BIC, run Ljung-Box & normality checks."),
    ("5. Forecasting", "Generate 12-month MMSE forecasts, 95% CIs, and evaluate RMSE/MAE/MAPE.")
]
for i, (st_title, st_body) in enumerate(steps):
    x = 0.6 + i * 2.48
    add_card(s3, x, 2.1, 2.28, 3.2, st_title, st_body, GOLD if i in (1, 3) else NAVY)

tb_note = s3.shapes.add_textbox(Inches(0.6), Inches(5.7), Inches(12.1), Inches(0.8))
p_n = tb_note.text_frame.paragraphs[0]
p_n.text = "Every modeling choice is driven by statistical evidence: we only introduce complexity (such as differencing or seasonal terms) when the data justify it."
p_n.font.size = Pt(15)
p_n.font.italic = True
p_n.font.color.rgb = SLATE

set_notes(s3, 3, "Analytical Roadmap",
          "This roadmap outlines our five-stage workflow, strictly following the Box-Jenkins cycle taught in the course.")

# ==============================================================================
# SLIDE 4: PART II — GETTING TO KNOW THE DATA (EDA)
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Part II — Exploratory Data Analysis", "Strong Upward Trend and Rising Volatility in Gold Prices", 4)

s4.shapes.add_picture("figures/01_gold_price_series.png", Inches(0.55), Inches(1.35), width=Inches(7.3))

add_table(s4, 8.05, 1.45, 4.7, 2.5,
          ["Statistic", "Value (USD/oz)"],
          [["Observations (N)", "322"], ["Mean", "$1,326.39"], ["Std. Dev.", "$923.60"],
           ["Minimum", "$260.00"], ["Median", "$1,248.00"], ["Maximum", "$5,020.00"]], font_size=12)

add_card(s4, 8.05, 4.2, 4.7, 2.4, "Key EDA Takeaways",
         "• Clear upward stochastic trend from $260 (2001) to $5,020 (Feb 2026).\n• Volatility expands as price level rises, motivating a log transformation.", NAVY)

set_notes(s4, 4, "Exploratory Data Analysis",
          "The raw series shows a strong upward trend and heteroskedasticity—price swings are much larger at $4,000/oz than at $300/oz. This directly motivates a variance-stabilizing log transformation.")

# ==============================================================================
# SLIDE 5: PART II — DECOMPOSITION & SEASONALITY CHECK
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Part II — Component Analysis", "Decomposition Confirms Negligible Seasonality", 5)

s5.shapes.add_picture("figures/02_decomposition.png", Inches(0.55), Inches(1.3), width=Inches(7.3))

add_bullets(s5, 8.05, 1.5, 4.7, 5.0, [
    ("Trend Component:", "Captures the sustained multi-decade appreciation in gold."),
    ("Seasonal Component:", "Fluctuates within ±1% around 1.00 — economically negligible."),
    ("Modeling Decision:", "Because no meaningful calendar seasonality exists, seasonal ARIMA (SARIMA) is unnecessary; we proceed with non-seasonal ARIMA.")
], font_size=14)

set_notes(s5, 5, "Component Analysis",
          "Multiplicative decomposition shows that the seasonal factor is tiny (±1%). Respecting the principle of parsimony, we do not force a seasonal SARIMA model onto the data.")

# ==============================================================================
# SLIDE 6: PART III — STATIONARITY & TRANSFORMATIONS
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Part III — Stationarity & Transformations", "Log Transformation and First Differencing Achieve Stationarity", 6)

s6.shapes.add_picture("figures/04_log_and_diff_series.png", Inches(0.55), Inches(1.35), width=Inches(6.9))

add_table(s6, 7.65, 1.4, 5.1, 2.6,
          ["Series", "ADF (p)", "KPSS (p)", "Result"],
          [["Price (c)", "0.39 (0.98)", "2.02 (≤0.01)", "Non-stat."],
           ["Log Price (c)", "-0.40 (0.91)", "2.39 (≤0.01)", "Non-stat."],
           ["Log Price (ct)", "-1.47 (0.84)", "0.38 (≤0.01)", "Non-stat."],
           ["Diff Log Price", "-12.32 (<0.001)", "0.15 (≥0.10)", "Stationary"]], font_size=11)

add_card(s6, 7.65, 4.3, 5.1, 2.35, "Determining Differencing Order (d = 1)",
         "• ADF (H₀: unit root) & KPSS (H₀: stationary) give confirmatory evidence.\n• Box-Cox λ = 0.20 supports log transform y_t = ln(P_t).\n• Δy_t rejects unit root (ADF p < 0.0001) & passes KPSS (p ≥ 0.10) → d = 1.", GOLD)

set_notes(s6, 6, "Stationarity & Transformations",
          "Weak stationarity requires a constant mean, constant finite variance, and an autocovariance depending only on lag k. Both ADF (null: unit root) and KPSS (null: stationary) confirm that Price and Log Price are non-stationary. After taking the natural log (supported by Box-Cox lambda = 0.20) to stabilize variance and first differencing (d = 1), ADF strongly rejects the unit root (p < 0.0001) and KPSS fails to reject stationarity (p >= 0.10). This confirmatory evidence establishes d = 1.")

# ==============================================================================
# SLIDE 7: PART IV — MODEL IDENTIFICATION
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Part IV — Model Identification (Stage 1)", "ACF & PACF of Δln(P_t) Point to Low-Order ARIMA(p,1,q)", 7)

s7.shapes.add_picture("figures/05_acf_pacf_diff.png", Inches(0.55), Inches(1.45), width=Inches(7.3))

add_bullets(s7, 8.05, 1.5, 4.7, 5.2, [
    ("Observed Pattern:", "Both ACF and PACF show a modest significant spike at lag 1 and little structure beyond lag 1."),
    ("Theoretical Signatures:", "MA(1) cuts off after lag 1 in ACF; AR(1) cuts off after lag 1 in PACF."),
    ("Candidate Models:", "We test low-order models with drift (trend='t'): ARIMA(0,1,0), (1,1,0), (0,1,1), (1,1,1), (2,1,0), and (0,1,2).")
], font_size=14)

set_notes(s7, 7, "Model Identification",
          "Inspecting the ACF and PACF of monthly log-returns reveals a single significant spike at lag 1, leading us to test low-order AR, MA, and ARMA candidates with d = 1 and drift.")

# ==============================================================================
# SLIDE 8: PART V — PARAMETER ESTIMATION & MODEL SELECTION
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Part V — Parameter Estimation (Stage 2)", "ARIMA(0,1,1) with Drift Selected via Lowest AIC and BIC", 8)

add_table(s8, 0.6, 1.4, 6.2, 3.2,
          ["Model (with drift)", "LogLik", "AIC", "BIC"],
          [["ARIMA(0,1,1)*", "590.49", "-1174.97", "-1163.77"],
           ["ARIMA(1,1,0)", "589.85", "-1173.70", "-1162.50"],
           ["ARIMA(0,1,2)", "590.81", "-1173.63", "-1158.69"],
           ["ARIMA(2,1,0)", "590.78", "-1173.57", "-1158.64"],
           ["ARIMA(1,1,1)", "590.76", "-1173.51", "-1158.58"],
           ["ARIMA(0,1,0)", "585.65", "-1167.30", "-1159.83"]], font_size=12)

add_card(s8, 7.1, 1.4, 5.6, 2.5, "Estimated ARIMA(0,1,1) Equation",
         "Δln(P_t) = 0.0087 + ε_t + 0.1898 ε_{t-1},   σ² = 0.0013\n\n• Drift μ = 0.0087 (SE = 0.002, p < 0.001)\n• MA(1) θ₁ = 0.1898 (SE = 0.052, p < 0.001)", GOLD)

add_card(s8, 7.1, 4.15, 5.6, 2.3, "Selection Rationale",
         "ARIMA(0,1,1) with drift achieves both the lowest AIC (-1174.97) and lowest BIC (-1163.77), satisfies invertibility (|θ₁| < 1), and is highly parsimonious.", NAVY)

set_notes(s8, 8, "Parameter Estimation",
          "We estimate all six candidate models via Maximum Likelihood on the 310-month training sample. ARIMA(0,1,1) with drift wins on both AIC (-1174.97) and BIC (-1163.77). What does 'drift' mean? In an I(1) model, drift (mu = 0.0087) is the constant term in the differenced equation Δln(P_t) = mu + e_t + theta_1 e_{t-1}. It represents the average monthly growth rate (~0.87%/month, or ~10.4% annualized) of log gold prices. Without drift, multi-step forecasts would flatten out; with drift, they project the long-run upward trend.")

# ==============================================================================
# SLIDE 9: PART VI — DIAGNOSTIC CHECKING
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Part VI — Diagnostic Checking (Stage 3)", "Residuals Behave as White Noise; Mild Leptokurtosis Observed", 9)

s9.shapes.add_picture("figures/06_diagnostics.png", Inches(0.55), Inches(1.35), width=Inches(7.0))

add_bullets(s9, 7.8, 1.45, 4.9, 5.2, [
    ("Zero Mean:", "Residual mean = -0.000027 (SD = 0.0359), confirming unbiasedness."),
    ("Ljung-Box Test (H₀: no autocorrelation):", "Q(10) = 5.22 (p = 0.876), Q(20) = 17.02 (p = 0.652) → fail to reject H₀; residuals are white noise."),
    ("Jarque-Bera Test (H₀: normality):", "JB = 11.17 (p = 0.0038) → mild fat tails, a standard stylized fact of financial returns."),
    ("Why GARCH is Needed:", "ARIMA assumes constant variance (σ²) and cannot capture volatility clustering; GARCH models time-varying conditional variance for sharper CIs."),
    ("Verdict:", "ARIMA(0,1,1) with drift is adequate for the conditional mean.")
], font_size=14)

set_notes(s9, 9, "Diagnostic Checking",
          "In Stage 3, we check whether the residuals behave like white noise. The residual mean is -0.000027, and Ljung-Box tests at lags 10 (p = 0.876) and 20 (p = 0.652) confirm no remaining autocorrelation. However, the Jarque-Bera test (p = 0.0038) reveals mild leptokurtosis (fat tails). Why is GARCH needed? Because ARIMA assumes constant variance (sigma^2), it cannot capture volatility clustering—where large shocks are followed by large shocks. A GARCH model would capture this time-varying conditional variance for sharper confidence intervals.")

# ==============================================================================
# SLIDE 10: PART VII — FORECASTING SETUP & MMSE PRINCIPLE
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Part VII — Forecasting Methodology", "MMSE Forecasting Principle and Back-Transformation", 10)

add_card(s10, 0.6, 1.5, 5.9, 2.5, "Minimum Mean-Square-Error (MMSE) Principle",
         "The optimal h-step-ahead forecast is the conditional expectation:\nŷ_{T+h|T} = E[ y_{T+h} | y_T, y_{T-1}, ... ]\n\nFor ARIMA(0,1,1) with drift, multi-step forecasts grow linearly in log-space at rate μ = 0.0087/month.", NAVY)

add_card(s10, 6.8, 1.5, 5.9, 2.5, "Back-Transformation & Uncertainty",
         "Point forecasts and 95% confidence intervals are exponentiated from ln(P_t) back to USD/oz:\nP̂_{T+h|T} = exp(ŷ_{T+h|T})\n\nForecast error variance grows with horizon h, widening the 95% CIs.", GOLD)

add_card(s10, 0.6, 4.3, 12.1, 2.1, "Chronological Out-of-Sample Evaluation",
         "• Training Sample: Jan 2000 – Oct 2025 (n = 310)  →  Model estimated strictly on training data.\n• Holdout Test Sample: Nov 2025 – Oct 2026 (h = 12)  →  Forecasts compared against actuals using RMSE, MAE, and MAPE.", NAVY)

set_notes(s10, 10, "Forecasting Methodology",
          "We generate 12-month-ahead MMSE forecasts on log-prices and exponentiate back to USD/oz, evaluating against the 12-month holdout sample.")

# ==============================================================================
# SLIDE 11: PART VII — OUT-OF-SAMPLE FORECAST RESULTS
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Part VII — Forecast Evaluation", "12-Month Out-of-Sample Forecast Achieves 7.21% MAPE", 11)

s11.shapes.add_picture("figures/07_forecast_vs_actual.png", Inches(0.55), Inches(1.4), width=Inches(7.6))

add_table(s11, 8.35, 1.45, 4.4, 2.0,
          ["Metric (h = 12)", "Value"],
          [["RMSE", "$388.69"], ["MAE", "$328.47"], ["MAPE", "7.21%"], ["95% CI Coverage", "11 / 12 months"]], font_size=13)

add_card(s11, 8.35, 3.75, 4.4, 2.7, "Forecast Interpretation",
         "• 11 of 12 actual monthly prices fall inside the 95% confidence interval.\n• Only Feb 2026 ($5,020/oz) slightly exceeded the upper bound ($5,007.34/oz).\n• End-of-horizon CI: $3,435.50 – $6,081.71.", NAVY)

set_notes(s11, 11, "Forecast Evaluation",
          "Evaluating our 12-month out-of-sample forecasts against actual holdout prices (Nov 2025 – Oct 2026), we achieve an RMSE of $388.69, MAE of $328.47, and MAPE of 7.21%. Crucially, 11 out of 12 actual monthly prices fall inside the 95% confidence interval; only the February 2026 spike to $5,020/oz slightly exceeded the upper bound of $5,007.34/oz.")

# ==============================================================================
# SLIDE 12: PART VIII — ECONOMIC INTERPRETATION
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Part VIII — Economic Interpretation", "What the Results Mean for Financial Decision-Makers", 12)

add_bullets(s12, 0.6, 1.5, 12.0, 5.0, [
    ("Long-Run Drift:", "The estimated drift μ = 0.0087/month (~10.4% annualized) reflects gold's persistent upward trajectory over 2000–2025."),
    ("Short-Term Momentum:", "The significant MA(1) term (θ₁ = 0.1898) indicates that monthly shocks carry modest one-month persistence."),
    ("Treasury & Hedging:", "A 7.21% MAPE over 12 months provides a disciplined baseline for budgeting, while widening 95% CIs quantify upside/downside risk for option hedging."),
    ("Portfolio Allocation:", "Realistic uncertainty bounds prevent overconfidence in point forecasts during volatile macro regimes.")
], font_size=16)

set_notes(s12, 12, "Economic Interpretation",
          "Translating our statistical results into finance: the model captures gold's ~10.4% annualized drift and one-month shock persistence, offering a practical baseline and risk envelope.")

# ==============================================================================
# SLIDE 13: PART VIII — LIMITATIONS & EXTENSIONS
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
add_header(s13, "Part VIII — Limitations & Future Work", "Honest Assessment of Methodological Boundaries", 13)

add_card(s13, 0.6, 1.6, 5.9, 4.5, "Current Limitations",
         "• Univariate Scope: ARIMA relies solely on past gold prices and cannot anticipate exogenous shocks (e.g., Fed rate surprises, geopolitical crises).\n\n• Mild Fat Tails: Jarque-Bera (p = 0.0038) indicates leptokurtosis, meaning extreme moves occur slightly more often than normal CIs assume.", NAVY)

add_card(s13, 6.8, 1.6, 5.9, 4.5, "Potential Extensions",
         "• Volatility Modeling: Fit ARMA-GARCH models to capture time-varying volatility clustering.\n\n• Multivariate Models: Incorporate macroeconomic covariates (real interest rates, USD index, inflation expectations) via ARIMAX or VAR.", GOLD)

set_notes(s13, 13, "Limitations & Future Work",
          "We honestly acknowledge two key limitations: univariate ARIMA omits exogenous macro drivers, and mild fat tails suggest GARCH extensions could refine interval forecasts.")

# ==============================================================================
# SLIDE 14: PART VIII — CONCLUSION
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
add_header(s14, "Part VIII — Conclusion", "Summary & Answer to the Research Question", 14)

add_card(s14, 0.6, 1.5, 12.1, 1.8, "Answer to the Research Question",
         "Yes — a parsimonious Box-Jenkins ARIMA(0,1,1) with drift model on log gold prices captures the series' linear dynamics, passes all autocorrelation diagnostics, and delivers a 7.21% MAPE over a 12-month out-of-sample horizon with 91.7% (11/12) 95% CI coverage.", GOLD)

add_bullets(s14, 0.6, 3.6, 12.1, 3.0, [
    ("Stationarity:", "Log transformation + first differencing (d = 1) resolved non-stationarity (ADF p < 0.0001)."),
    ("Model Adequacy:", "Ljung-Box tests confirmed white-noise residuals (p = 0.876 at lag 10; p = 0.652 at lag 20)."),
    ("Final Takeaway:", "Box-Jenkins ARIMA provides a transparent, reproducible baseline for gold price forecasting when paired with honest uncertainty quantification.")
], font_size=15)

set_notes(s14, 14, "Conclusion",
          "In conclusion, the Box-Jenkins methodology successfully models monthly gold prices, providing an accurate, transparent, and well-calibrated 12-month forecast.")

prs.save("presentation/gold_price_forecasting_presentation.pptx")
with open("presentation/speaker_notes.md", "w") as f:
    f.write("# Speaker Notes: Monthly Gold Price Time Series Presentation\n\n")
    f.write("\n".join(speaker_notes_log))

print("Presentation and speaker notes generated successfully.")
