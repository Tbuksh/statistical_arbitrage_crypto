
# Cryptocurrency Statistical Arbitrage

### Systematic Investment Research | Momentum, Reversal & Cointegration

**Research focus:** Quantitative investment strategies · Statistical hypothesis testing · Portfolio construction · Risk-adjusted performance · Research infrastructure · Modeling and simulation

**Statistical arbitrage** is a systematic investment approach that uses statistical analysis to identify potentially predictable patterns in asset returns or relative prices, with the objective of generating risk-adjusted returns through disciplined trading strategies.

This project evaluates systematic momentum and short-term reversal strategies, their combination in a blended portfolio, and conditional cointegration-based pairs trading in BTC–ETH and ETH–SOL.

The research investigates four hypotheses:

- **Momentum:** Whether assets exhibiting stronger historical returns continue to outperform.
- **Short-term reversal:** Whether recent price movements reverse over shorter horizons.
- **Blended portfolio:** Whether combining momentum and reversal signals improves portfolio-level risk-adjusted performance.
- **Cointegration-based pairs trading:** Whether statistically stable relative-price relationships can support conditional BTC–ETH and ETH–SOL pairs-trading signals.

The research follows a systematic investment workflow encompassing hypothesis formulation, historical data validation, signal development, portfolio construction, transaction-cost-aware backtesting, statistical evaluation, and investment conclusions.

---

## 1. Executive Research Summary

The research evaluates four investment hypotheses using historical Binance daily OHLCV data for eight cryptocurrency markets from January 2022 through December 2024. Momentum, reversal, and blended strategies were backtested using a next-open execution model. Cointegration diagnostics informed conditional BTC–ETH and ETH–SOL pairs-trading backtests.

**Key findings:**

- **Momentum:** Strongest relative long/short performer, generating a **15.02% annualized compounded net return**, **0.6161 Sharpe ratio**, and **−38.45% maximum drawdown** at the 20 bps base-cost assumption. Results deteriorated materially under higher execution costs.
- **Short-term reversal:** Generated a **−69.00% annualized net return**, providing no economic support for the tested reversal investment strategy.
- **Blended portfolio:** The 50/50 momentum–reversal combination returned **−30.88% annualized** and did not improve portfolio outcomes.
- **Pairs trading:** BTC–ETH generated **no executed positions** under its predefined conditions; ETH–SOL produced a **−8.52% cumulative net return**. Neither supported deployment.
- **Statistical uncertainty:** Momentum's positive estimated BTC-adjusted alpha was not statistically significant (HAC p = 0.3441); bootstrap confidence intervals for its mean return and Sharpe ratio included zero.

**Investment conclusion:** Momentum warrants further research, but transaction-cost sensitivity, statistical uncertainty, and implementation constraints prevent claims of a robust, deployable trading advantage.

The project demonstrates hypothesis-driven systematic investment research methodology and the construction of a Python-based portfolio simulation and evaluation workflow—including the disciplined rejection of unsupported strategies.

---

## 2. Research Objectives

The central research question is:

**Can systematic investment strategies based on momentum, short-term reversal, blended signals, and conditional cointegration-based pairs trading generate economically meaningful net risk-adjusted returns in cryptocurrency markets?**

Four hypotheses were investigated:

| Hypothesis | Research question | Historical conclusion |
|---|---|---|
| H1 — Momentum | Can cross-sectional momentum generate economically meaningful net risk-adjusted returns? | Positive development and 2024 validation results; robustness not established |
| H2 — Reversal | Can short-term reversal generate positive net risk-adjusted returns? | Not supported |
| H3 — Blending | Does a 50/50 momentum–reversal combination improve risk-adjusted performance? | Not supported |
| H4 — Cointegration | Can conditional cointegration-based pairs trading generate profitable net returns? | Not supported for the tested BTC–ETH and ETH–SOL strategies |

---

## 3. Data and Research Methodology

| Component | Specification |
|---|---|
| Data source | Binance Spot historical daily OHLCV |
| Historical research period | January 2022 – December 2024 |
| Development / validation data split | 2022–2023 / 2024 |
| Reported portfolio observations | 1,095 daily return observations (729 development; 366 validation), including inactive days |
| Asset universe | ADA, BNB, BTC, DOGE, ETH, LTC, SOL, XRP (USDT pairs) |
| Main strategies | Cross-sectional momentum, one-day reversal, 50/50 blended portfolio |
| Pairs research | BTC–ETH and ETH–SOL conditional pairs; Engle–Granger, rolling hedge ratios and spread diagnostics |
| Portfolio construction | Hypothetical dollar-neutral long/short; long-only implementation sensitivities |
| Execution | Signals after day *t* UTC close; earliest execution at day *t+1* UTC open; open-to-open valuation |
| Transaction-cost scenarios | 0, 7, 20, and 40 bps per executed notional |
| Primary cost assumption | 20 bps (7 bps commission + 13 bps slippage) |
| Annualization / risk-free rate | 365 calendar days / 0% annual risk-free rate |
| Evaluation metrics | Cumulative and geometric annualized returns, volatility, Sharpe, Sortino, maximum drawdown, Calmar, calendar-year and regime analysis, BTC benchmark regressions with HAC standard errors, bootstrap uncertainty, and accounting checks |
| Final holdout data period | January 2025 onward reserved and excluded |

### Research Design

**Signal development**

Momentum and reversal signals were constructed from historically available price features and converted into systematic portfolio target weights. A predefined 50/50 blend combined the two sets of weights.

**Portfolio construction**

The baseline evaluates hypothetical dollar-neutral long/short portfolios with persistent signed holdings. Fully invested and cash-preserving long-only variants provide implementation sensitivity checks; their different exposures limit direct comparisons with the baseline.

**Execution assumptions**

Signals are formed after the completed UTC bar on day *t*. Rebalancing occurs no earlier than the next daily open (*t+1*); returns are marked using subsequent opening prices. Missing-price and historical-boundary checks restrict execution and valuation to eligible observations.

**Performance and statistical analysis**

Annualized compounded return is geometric, while the Sharpe ratio uses the arithmetic mean daily excess return divided by daily standard deviation, multiplied by √365. The assumed risk-free rate is zero. The research also assesses benchmark-adjusted alpha with HAC standard errors, market regimes, bootstrap confidence intervals, cost sensitivity, and rolling cointegration stability.

### Research Infrastructure and Evaluation Engine

The project implements a Python-based historical investment research workflow connecting data acquisition, feature engineering, signal development, portfolio simulation, statistical validation, and reporting.

The infrastructure comprises five components:

1. **Historical data pipeline:** Collects and validates Binance OHLCV data, checks market coverage and historical eligibility, aligns assets, and exports research datasets.
2. **Signal generation and portfolio construction:** Develops momentum, reversal, and blended targets, alongside rolling cointegration and conditional pairs-trading signals.
3. **Backtesting and simulation engine:** Maintains signed asset quantities, cash, marked equity, portfolio drift, rebalancing turnover, and modeled transaction costs using next-open execution.
4. **Performance evaluation engine:** Computes net returns, compounded equity, annualized risk and return, drawdowns, and implementation and cost sensitivities.
5. **Statistical validation and reporting:** Produces BTC benchmark regressions, regime diagnostics, bootstrap confidence intervals, pairs-trading assessments, integrity checks, and research reports.

The sequential notebooks separate upstream research and backtesting from downstream reporting; Notebook 07 reads Notebook 06 outputs rather than rerunning strategy simulations.

**Engineering scope:** This is a historical research and evaluation workflow, not a live-trading or production execution system. Saved notebook checks provide internal consistency evidence, but independent fresh-kernel end-to-end reproduction remains outstanding.

---

## 4. Historical Performance

**Base scenario: 20 bps transaction costs; hypothetical long/short portfolios; January 2022–December 2024**

| Metric | Momentum | Blended | Reversal |
|---|---:|---:|---:|
| Cumulative net return | +52.18% | −66.98% | −97.02% |
| Annualized compounded return | +15.02% | −30.88% | −69.00% |
| Annualized volatility | 29.73% | 14.77% | 27.53% |
| Sharpe ratio | 0.6161 | −2.4256 | −4.1062 |
| Maximum drawdown | −38.45% | −69.92% | −97.13% |

Momentum outperformed the other tested long/short strategies but experienced a substantial drawdown. The blended portfolio reduced volatility without improving net profitability; differences in effective exposure also affect comparability.

![Historical portfolio equity curves](figures/06_backtesting_and_validation/historical_portfolio_equity.png)

*Historical simulated portfolio equity under the modeled execution and cost assumptions; the chart should be interpreted alongside drawdowns and statistical uncertainty.*

### Development vs. Validation

| Momentum metric | Development (2022–2023) | Validation (2024) |
|---|---:|---:|
| Cumulative net return | +20.00% | +26.81% |
| Annualized compounded return | +9.56% | +26.73% |
| Sharpe ratio | 0.4619 | 0.8820 |

The 2024 results are a chronological historical validation segment, **not** the reserved 2025–2026 final holdout.

### Transaction-Cost Sensitivity

| Cost assumption | Momentum cumulative net return | Momentum annualized compounded return |
|---|---:|---:|
| 0 bps | +168.24% | +38.94% |
| 7 bps | +119.97% | +30.05% |
| 20 bps | +52.18% | +15.02% |
| 40 bps | −13.67% | −4.78% |

The momentum strategy's historical profitability was materially sensitive to transaction costs. The 0 bps row is a separately simulated zero-cost scenario, not an assumption that execution is frictionless in practice.

![Transaction-cost sensitivity](figures/06_backtesting_and_validation/transaction_cost_sensitivity.png)

*Higher modeled trading costs materially weaken the momentum strategy’s historical net performance.*

---

## 5. Statistical Validation and Research Findings

### Momentum

Momentum generated positive net returns in both the development and chronological validation periods. However, the BTC-adjusted annualized **arithmetic** alpha estimate of **+16.19%** was not statistically significant (**HAC p = 0.3441**).

Moving-block bootstrap 95% confidence intervals included zero for both annualized arithmetic mean return (**−15.07% to +58.22%**) and Sharpe ratio (**−0.5817 to +1.7321**). Descriptive regime analysis showed different conditional returns across volatility and activity environments, but those comparisons do not establish a reliable regime-dependent advantage.

![Momentum bootstrap uncertainty](figures/06_backtesting_and_validation/momentum_bootstrap_uncertainty.png)

*Bootstrap uncertainty intervals include zero; the historical results do not establish a statistically reliable positive return or Sharpe ratio.*

**Research interpretation:** Positive historical performance and improved 2024 validation results do not, by themselves, establish statistically reliable positive alpha.

### Reversal and Blended Strategies

Reversal produced negative net performance across all tested transaction-cost scenarios. The blended strategy generated a positive cumulative return only in the zero-cost scenario and negative returns at 7, 20, and 40 bps.

**Research interpretation:** Combining signals can reduce measured volatility without producing better economic performance.

### Cointegration and Conditional Pairs Trading

The project includes exploratory cointegration tests, rolling stability checks, and conditional pairs-trading signals. These analyses use **different samples and window specifications**, so their p-values should not be treated as interchangeable.

| Analysis | Result |
|---|---:|
| BTC–ETH later full-sample Engle–Granger test (917 aligned observations) | p ≈ 0.041 |
| BTC–ETH 2024 subperiod Engle–Granger test | p ≈ 0.957 |
| BTC–ETH rolling 365-day windows significant at 5% | 9.58% |
| BTC–ETH separate 180-day rolling screen significant at 5% | 12.62% (93 of 737 windows) |
| ETH–SOL 180-day rolling screen significant at 5% | 4.07% (30 of 737 windows) |

An earlier BTC–ETH exploratory test on a different eligible sample reported p ≈ 0.082; the discrepancy reinforces the need to specify sample construction and estimation windows when interpreting cointegration evidence.

![Rolling cointegration stability](figures/05_strategy_development/rolling_cointegration_stability.png)

*Rolling cointegration diagnostics illustrate the sensitivity of the relationship to the estimation window; full-sample significance alone is insufficient evidence of stability.*

**Conditional pairs-trading results (20 bps baseline):**

| Pair | Cumulative net return | Research finding |
|---|---:|---|
| BTC–ETH | 0.00% | No executed positions under the specified entry and eligibility rules |
| ETH–SOL | −8.52% | Limited activity; negative historical net result |

**Research decision:** Neither the static BTC–ETH hypothesis nor the tested conditional pairs-trading specifications provide sufficient evidence for deployment. A significant full-sample test does not establish stable, economically tradable cointegration.

---

## 6. Research Workflow and Reproducibility

The research is organized into seven sequential Jupyter notebooks.

| Notebook | Purpose |
|---|---|
| `01_research_framework_hypothesis_development.ipynb` | Research framework, investment hypotheses, and evaluation criteria |
| `02_historical_data_collection_cleaned.ipynb` | Historical data acquisition, quality controls, and coverage |
| `03_eda_momentum_reversal.ipynb` | Exploratory return, volatility, liquidity, and correlation analysis |
| `04_clean_transform_feature_engineering.ipynb` | Data transformation, historical feature construction, and point-in-time checks |
| `05_strategy_development.ipynb` | Momentum, reversal, blended, and conditional pairs-trading strategy development |
| `06_backtesting_and_validation.ipynb` | Next-open backtesting, portfolio accounting, transaction costs, and statistical validation |
| `07_performance_evaluation_and_reporting.ipynb` | Consolidated performance analysis, research reporting, and integrity checks |

These are the notebook names represented by the reviewed uploads; repository paths should be updated to match the final committed filenames.

The reporting notebook consumes saved results from Notebook 06, separating simulation and performance calculation from presentation. Saved reporting checks pass for the available outputs, including baseline reconciliation, cost sensitivity, benchmark regression coverage, and report exports.

**Reproducibility status:** The saved notebooks document completed historical research and reporting. A clean-environment, fresh-kernel, end-to-end reproduction has **not** been independently verified. The 2025–2026 final holdout remains excluded.

---

## 7. Research Limitations

The most important limitations are:

1. **Execution feasibility:** Hypothetical short positions cannot be implemented directly through ordinary unleveraged Binance Spot trading; the long-only variants have materially different market exposure.
2. **Trading costs and financing:** The 20 bps baseline models commission and slippage but does not fully incorporate short borrowing, financing, margin, liquidation, funding, or market impact.
3. **Statistical uncertainty:** Momentum's estimated positive BTC-adjusted alpha is not statistically significant; bootstrap confidence intervals include zero.
4. **Cointegration stability:** Full-sample, subperiod, and rolling-window tests produce mixed evidence; conditional pairs strategies were inactive or unprofitable.
5. **Portfolio comparability:** Baseline long/short, blended, and long-only implementations have different exposure and cash characteristics; direct performance comparisons require care.
6. **Model and sample risk:** Eight assets and the 2022–2024 historical window may not generalize to other markets, regimes, or transaction-cost conditions. A BTC-only regression is not a comprehensive risk-factor model.
7. **Research reproducibility:** Saved checks support internal consistency, but clean-environment, fresh-kernel reproduction remains outstanding.
8. **Final validation:** The reserved 2025–2026 holdout has not been evaluated, and no live performance is claimed.

These limitations guide further research and prevent premature claims of deployment readiness.

---

## 8. Future Research

Future research will build on the findings and limitations of Version 1, investigating whether systematic investment strategies can achieve more robust and economically meaningful risk-adjusted performance.

The following extensions are proposed and have not been implemented or validated as part of Version 1.

### 8.1 Ensemble Machine Learning

Version 1 found that momentum generated positive historical net returns, while reversal and blended strategies underperformed. However, momentum's estimated BTC-adjusted alpha was not statistically significant.

Future research will investigate whether Random Forest, Gradient Boosting, stacking, voting, and blending models can improve signal selection, conditional allocation, and investment decisions relative to the existing rules-based strategies.

Evaluation will emphasize point-in-time features, chronological and walk-forward validation, transaction costs, turnover, drawdowns, and incremental risk-adjusted performance.

**Research question:** *Can ensemble machine learning improve the economic performance and statistical robustness of momentum and reversal strategies beyond the existing rules-based framework?*

### 8.2 Regime-Aware Strategy Evaluation

Version 1 identified differences in historical strategy performance across market conditions, but the exploratory regime findings did not establish a statistically reliable regime-dependent advantage.

Future research will investigate whether observable volatility, trend, and liquidity regimes help explain momentum and reversal performance, identify periods of cointegration instability, and support more effective strategy selection or portfolio risk management.

The analysis will compare unconditional strategies against regime-conditioned approaches while controlling for transaction costs, statistical uncertainty, and overfitting.

**Research question:** *Can observable market regimes improve strategy selection, cointegration stability assessment, and net risk-adjusted portfolio performance?*

### 8.3 U.S. Small-Cap Equities

Version 1 established a systematic research framework for historical data collection, feature engineering, signal construction, portfolio simulation, and statistical validation in cryptocurrency markets.

Future research will investigate whether this methodology generalizes to U.S. small-cap equities, incorporating point-in-time universe construction, corporate actions, delisting and survivorship-bias controls, equity risk factors, short-borrow constraints, liquidity, and market impact.

The extension will evaluate momentum, reversal, and potentially ensemble-derived signals using realistic trading assumptions and independent chronological validation.

**Research question:** *Can the systematic investment research framework identify statistically reliable and economically meaningful investment opportunities in U.S. small-cap equities?*

---

## 9. Research Conclusion

The principal finding is that **historical strategy performance must be evaluated jointly with transaction costs, statistical uncertainty, portfolio construction, and implementation feasibility**.

Momentum emerged as the strongest relative long/short candidate, while reversal, the blended strategy, and tested static or conditional pairs-trading approaches did not provide sufficient evidence to justify deployment under the evaluated specifications.

The next research stage is to establish stronger robustness and reproducibility before considering more complex predictive models or additional markets.

---

## Research Literature

The following is the project's initial foundational and cryptocurrency research reading list. Inclusion is **not** a claim that every paper has been critically reviewed or replicated. Some bibliographic details remain subject to verification.

1. **Markowitz, H. (1952).** [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). *The Journal of Finance*. — Portfolio diversification and risk.
2. **Sharpe, W. F. (1964).** [Capital Asset Prices: A Theory of Market Equilibrium Under Conditions of Risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x). *The Journal of Finance*. — Market risk and asset pricing.
3. **Fama, E. F. (1970).** [Efficient Capital Markets: A Review of Theory and Empirical Work](https://doi.org/10.1111/j.1540-6261.1970.tb00518.x). *The Journal of Finance*. — Market efficiency and return predictability.
4. **Fama, E. F., & French, K. R. (1993).** [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5). *Journal of Financial Economics*. — Risk-factor context for the proposed equity extension.
5. **Liu, Y., & Tsyvinski, A. (2021).** [Risks and Returns of Cryptocurrency](https://doi.org/10.1093/rfs/hhaa113). *The Review of Financial Studies*. — Cryptocurrency return characteristics.
6. **Dobrynskaya (2023).** [Cryptocurrency Momentum and Reversal](https://doi.org/10.3905/jai.2023.1.189). — Cryptocurrency momentum and reversal; full author details pending review.
7. **Zaremba et al. (2021).** [Up or Down? Short-Term Reversal, Momentum, and Liquidity Effects in Cryptocurrency Markets](https://doi.org/10.1016/j.irfa.2021.101908). — Return effects and liquidity; full author details pending review.
8. **Wen et al. (2022).** [Intraday Return Predictability in the Cryptocurrency Markets: Momentum, Reversal, or Both](https://doi.org/10.1016/j.najef.2022.101733). — Horizon-dependent return predictability; full author details pending review.
9. **Kozlowski et al. (2021).** [Cryptocurrency Return Reversals](https://doi.org/10.1080/13504851.2020.1784831). — Cryptocurrency reversals; full author details pending review.
11. **Gatev, E., Goetzmann, W. N., & Rouwenhorst, K. G. (2006).** [Pairs Trading: Performance of a Relative-Value Arbitrage Rule](https://doi.org/10.1093/rfs/hhj020). *The Review of Financial Studies*. — Foundational pairs-trading methodology.

*Independent quantitative investment research. Historical simulated results are not evidence of future profitability. For research and educational purposes only.*
