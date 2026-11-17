# Cryptocurrency Statistical Arbitrage — Systematic Strategy Research

Historical research evaluating cross-sectional momentum, short-term reversal, and blended long/short cryptocurrency strategies, alongside an exploratory BTC–ETH cointegration assessment. The project emphasizes point-in-time data controls, transaction-cost-aware backtesting, risk analysis, and transparent hypothesis evaluation.

**Status:** Version 1 — historical development research and reporting completed. **The 2025–2026 final test remains locked and excluded.** No out-of-sample or live-trading performance is claimed.

## Research objectives

This project investigates whether systematic signals can generate attractive **net, risk-adjusted returns** in cryptocurrency markets. It evaluates:

1. Whether cross-sectional momentum produces positive net returns.
2. Whether short-term reversal produces positive net returns.
3. Whether an equal-weight combination of momentum and reversal improves outcomes.
4. Whether BTC–ETH cointegration is sufficiently stable to justify a static pairs-trading hypothesis.

The objective is rigorous hypothesis testing, including documenting unsuccessful strategies—not assuming profitability.

## Data and methodology

- **Source:** Historical Binance spot-market daily OHLCV data.
- **Development data:** January 2022–December 2024; point-in-time eligibility and historical coverage checks applied.
- **Assets:** ADA/USDT, BNB/USDT, BTC/USDT, DOGE/USDT, ETH/USDT, LTC/USDT, SOL/USDT, XRP/USDT.
- **Portfolio evaluation:** 915 aligned daily holding periods, July 2022–December 2024.
- **Execution convention:** Signals at day *t* close; assumed execution at *t+1* close; holding return from *t+1* to *t+2*.
- **Strategies:** Dollar-neutral cross-sectional momentum, one-day reversal, and an unrenormalized equal-weight blend of their portfolio weights.
- **Cost assumptions:** 10, 20, and 30 basis points per unit of estimated turnover; **20 bps** is the primary scenario.
- **Evaluation:** Annualized geometric returns, volatility, Sharpe ratio, maximum drawdown, Calmar ratio, calendar-year and volatility-regime analysis, BTC benchmark regressions with HAC standard errors, and accounting sensitivity checks.

## Research workflow

| Notebook | Research stage |
|---|---|
| `01_market_and_strategy_selection.ipynb` | Research framework and strategy selection |
| `02_historical_data_collection.ipynb` | Historical data collection and coverage checks |
| `03_momentum_reversal_eda.ipynb` | Exploratory data analysis |
| `04_clean_transform_feature_engineering.ipynb` | Data cleaning, transformation, and feature engineering |
| `05_momentum_reversal_blended_strategy.ipynb` | Strategy development |
| `06_backtesting_and_validation.ipynb` | Historical backtesting and validation |
| `07_performance_evaluation_and_reporting.ipynb` | Performance evaluation and research reporting |

Notebooks are organized in numbered subdirectories under `notebooks/`. Notebook 07 consumes validated historical reporting outputs from Notebook 06 rather than rerunning the backtest.

## Historical results

**20 bps base transaction-cost scenario; development sample only**

| Metric | Momentum | Blend | Reversal |
|---|---:|---:|---:|
| Annualized return | +11.75% | −37.20% | −75.12% |
| Annualized volatility | 30.95% | 18.31% | 32.35% |
| Sharpe ratio | 0.51 | −2.45 | −4.12 |
| Maximum drawdown | −39.62% | −70.40% | −97.10% |

Momentum was the strongest of the evaluated strategies, but its drawdown was substantial and its performance was sensitive to trading costs.

### Transaction-cost sensitivity

| Cost scenario | Momentum annualized return |
|---|---:|
| Gross, before costs | +40.32% |
| 10 bps | +25.23% |
| 20 bps | +11.75% |
| 30 bps | −0.28% |

### Statistical evidence and hypothesis decisions

- **Momentum:** Positive estimated BTC-adjusted daily alpha (+0.0273%) under base costs, but **not statistically significant** (HAC p = 0.5749).
- **Volatility regimes:** Momentum's observed high-minus-low volatility-regime return difference was **not statistically significant** (HAC p = 0.3055).
- **Reversal and blend:** Negative net historical performance under all evaluated cost scenarios; the proposed equal-weight blend did not improve outcomes.
- **BTC–ETH pairs trading:** Full-sample Engle–Granger p ≈ 0.041, but 2024 p ≈ 0.957 and only 9.58% of rolling 365-day windows rejected the no-cointegration null at 5%. The evaluated **static pairs-trading specification was rejected** because evidence was not temporally stable.

**Conclusion:** The historical results identify momentum as the strongest *relative* candidate, but do **not** establish robust abnormal returns, a deployable trading advantage, or future profitability.

## Limitations

1. **Simulated execution, not live trading.** Dollar-neutral short exposures are hypothetical; ordinary unleveraged Binance spot trading cannot directly implement the short leg.
2. **Incomplete implementation costs.** Estimated turnover-based commissions and slippage do not fully capture borrowing, financing, funding, margin, liquidity, market impact, or terminal liquidation costs.
3. **Portfolio exposure comparability.** The blend is not gross-exposure-normalized after combining weights; its average gross exposure (0.6127) is lower than momentum's and reversal's (1.0).
4. **Accounting approximations.** Portfolio drift and turnover are modeled approximately; passing accounting identities does not demonstrate a fully self-financing executable portfolio.
5. **Limited historical scope.** Eight crypto spot pairs and a 2022–2024 development sample may not generalize across assets, exchanges, or market regimes.
6. **Statistical uncertainty.** Momentum's positive BTC-adjusted alpha and apparent high-volatility advantage were not statistically significant. A BTC-only benchmark does not control for every systematic crypto risk factor.
7. **Research selection and overfitting risk.** Strategy comparisons and exploratory tests may reflect development-sample selection; no independent final-test confirmation is reported.
8. **Final test not evaluated.** The reserved 2025–2026 period remains locked. This Version 1 README reports historical development findings only.

## Future research extensions

The following are **proposed extensions**, not implemented or validated findings of this repository. They are deliberately outside the scope of Version 1.

### 1. Ensemble machine learning for signal and portfolio decisions

Extend the existing rule-based momentum and reversal framework with ensemble models, drawing on the separate **small-cap equity momentum prediction using ensemble machine learning** research project. That project explores Random Forest, Gradient Boosting, stacking, voting, and blending approaches to directional prediction and investment signal generation.

Potential experiments include:

- **Signal prediction:** Use lagged momentum, reversal, volatility, volume, and cross-sectional features to estimate future return direction or expected returns, rather than relying exclusively on fixed ranking rules.
- **Signal combination:** Compare Random Forest, Gradient Boosting, voting, stacking, and blending against the existing deterministic momentum/reversal baselines.
- **Decision layer:** Translate predictions and calibrated confidence into asset ranking, trade selection, position sizing, and turnover-aware portfolio weights; optionally abstain from low-confidence trades.
- **Regime adaptation:** Test whether model selection or signal weighting conditional on historically observable volatility regimes improves stability, without assuming that the current regime result is statistically reliable.
- **Economic evaluation:** Compare net Sharpe, drawdown, turnover, cost sensitivity, and benchmark-adjusted returns—not only accuracy, F1, or ROC-AUC.

**Validation requirement:** Use chronological training and validation with point-in-time features, leakage-safe stacking, and walk-forward evaluation. Freeze model and portfolio decisions before any separately authorized final holdout test. A more accurate classifier is useful only if it improves investment decisions after costs and risk constraints.

**Research question:** *Do ensemble learning methods improve the economic quality and robustness of momentum/reversal investment decisions relative to the existing rule-based framework?*

### 2. Transfer the framework to U.S. small-cap equities

Apply the same research sequence—hypothesis formulation, historical data validation, signal construction, cost-aware backtesting, statistical testing, and reporting—to a point-in-time U.S. small-cap stock universe.

Key adaptations would include:

- **Universe construction:** Historical market-cap eligibility, listing and delisting histories, survivorship-bias controls, corporate actions, splits, and dividends.
- **Equity market structure:** Exchange calendars, trading halts, market hours, bid–ask spreads, liquidity, and stock-borrow availability and costs for short positions.
- **Portfolio design:** Sector and factor exposure controls, concentration limits, capacity constraints, and realistic small-cap market-impact assumptions.
- **Benchmarks:** Small-cap equity benchmarks and relevant equity risk factors, rather than BTC alone.
- **Model comparison:** Evaluate the existing rule-based momentum/reversal/blend framework alongside the separate small-cap ensemble ML methodology under consistent portfolio and transaction-cost assumptions.
- **Validation:** Chronological walk-forward research and a separately reserved, untouched final test period.

**Research question:** *Does the framework generalize from cryptocurrency markets to U.S. small-cap equities, and do ensemble-derived signals improve net risk-adjusted portfolio outcomes?*

These extensions are intended to test **generalizability and incremental decision value**, not to presume improvements.

## Reproducibility and research status

The seven notebooks document the development workflow and the assumptions used to generate the reported historical results. The final reporting notebook reads the historical outputs exported by the backtesting notebook.

**Version 1:** Historical research and reporting draft completed. A separate fresh-kernel reproduction and GitHub publication review should be completed before describing the repository as independently reproducible. The 2025–2026 final test remains excluded.

## Research literature — \

The following is the project's initial foundational and cryptocurrency research reading list. Inclusion is **not** a claim that every paper has been critically reviewed or replicated. Bibliographic details for entry 10 remain unverified.

1. **Markowitz, H. (1952).** [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). *The Journal of Finance*. — Portfolio diversification and risk.
2. **Sharpe, W. F. (1964).** [Capital Asset Prices: A Theory of Market Equilibrium Under Conditions of Risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x). *The Journal of Finance*. — Market risk and asset pricing.
3. **Fama, E. F. (1970).** [Efficient Capital Markets: A Review of Theory and Empirical Work](https://doi.org/10.1111/j.1540-6261.1970.tb00518.x). *The Journal of Finance*. — Market efficiency and return predictability.
4. **Fama, E. F., & French, K. R. (1993).** [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5). *Journal of Financial Economics*. — Risk-factor context for the proposed equity extension.
5. **Liu, Y., & Tsyvinski, A. (2021).** [Risks and Returns of Cryptocurrency](https://doi.org/10.1093/rfs/hhaa113). *The Review of Financial Studies*. — Cryptocurrency return characteristics.
6. **Dobrynskaya (2023).** [Cryptocurrency Momentum and Reversal](https://doi.org/10.3905/jai.2023.1.189). — Cryptocurrency momentum and reversal; full author details pending review.
7. **Zaremba et al. (2021).** [Up or Down? Short-Term Reversal, Momentum, and Liquidity Effects in Cryptocurrency Markets](https://doi.org/10.1016/j.irfa.2021.101908). — Return effects and liquidity; full author details pending review.
8. **Wen et al. (2022).** [Intraday Return Predictability in the Cryptocurrency Markets: Momentum, Reversal, or Both](https://doi.org/10.1016/j.najef.2022.101733). — Horizon-dependent return predictability; full author details pending review.
9. **Kozlowski et al. (2021).** [Cryptocurrency Return Reversals](https://doi.org/10.1080/13504851.2020.1784831). — Cryptocurrency reversals; full author details pending review.
10. **Tzouvanas et al. (2020) — provisional entry.** Exact paper title, authorship, and publication link **not yet verified**. Retained as a literature-catalog placeholder, **not as a verified citation or evidentiary source**.
11. **Gatev, E., Goetzmann, W. N., & Rouwenhorst, K. G. (2006).** [Pairs Trading: Performance of a Relative-Value Arbitrage Rule](https://doi.org/10.1093/rfs/hhj020). *The Review of Financial Studies*. — Foundational pairs-trading methodology.

### Additional literature informing the proposed ensemble-ML extension

- Zhao, A. B., & Cheng, T. (2022). [Stock return prediction: Stacking a variety of models](https://www.sciencedirect.com/science/article/pii/S0927539822000342). *Journal of Empirical Finance*.
- Mekelburg, E., & Strauss, J. (2024). [Pooling and winsorizing machine learning forecasts to predict stock returns with high-dimensional data](https://www.sciencedirect.com/science/article/pii/S0927539824000732). *Journal of Empirical Finance*.

*For research and educational purposes only. Not investment advice.*
