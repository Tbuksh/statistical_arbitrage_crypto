# Cryptocurrency Statistical Arbitrage

### Systematic Investment Research | Momentum, Reversal & Cointegration

**Research focus:** Quantitative investment strategies · Statistical hypothesis testing · Portfolio construction · Risk-adjusted performance · Research infrastructure · Modeling and simulation

**Statistical arbitrage** is a systematic investment approach that uses statistical analysis to identify potentially predictable patterns in asset returns or relative prices, with the objective of generating risk-adjusted returns through disciplined trading strategies.

Version 2 evaluates systematic momentum and volume-conditioned short-term reversal strategies, their combination in a blended portfolio, and conditional cointegration-based pairs trading in BTC–ETH and ETH–SOL. It extends an initial eight-asset study to 50 candidate cryptocurrencies, dynamically selecting up to 40 historically eligible assets for cross-sectional analysis.

The research investigates four hypotheses:

- **Momentum:** Whether assets exhibiting stronger historical returns continue to outperform.
- **Short-term reversal:** Whether recent underperformance, particularly when conditioned on trading volume, predicts subsequent relative outperformance.
- **Blended portfolio:** Whether combining momentum and reversal signals improves portfolio-level risk-adjusted performance.
- **Cointegration-based pairs trading:** Whether statistically stable relative-price relationships can support conditional BTC–ETH and ETH–SOL pairs-trading signals.

The research follows a systematic investment workflow encompassing hypothesis formulation, historical data validation, signal development, portfolio construction, transaction-cost-aware backtesting, statistical evaluation, and investment conclusions.

---

## 1. Executive Research Summary

Version 2 evaluates four investment hypotheses using historical Binance daily OHLCV data for **50 candidate USDT cryptocurrency markets** from January 2022 through December 2024. A point-in-time eligibility and trailing 30-day USDT quote-volume screen selects **up to 40 assets per day** for cross-sectional evaluation. Six portfolio implementations—momentum, four reversal variants, and a blended strategy—were backtested using next-open execution. Cointegration diagnostics informed conditional BTC–ETH and ETH–SOL pairs-trading backtests.

### Research Evolution — Why Expand the Cryptocurrency Universe?

Version 1 established the initial research workflow using eight fixed cryptocurrencies and identified momentum as the strongest relative strategy, while reversal, blending, and conditional pairs trading showed limited robustness. Version 2 builds on that investigation rather than treating the original findings as independent confirmation.

**Technical motivation:** Cross-sectional momentum and reversal are relative-ranking strategies: portfolio construction depends on the number, diversity, and historical availability of securities that can be ranked on each date. An eight-asset universe provides few independent ranking opportunities, concentrates weights in a small number of names, and makes outcomes sensitive to individual assets. Expanding the candidate set to 50 improves the breadth of cross-sectional comparisons and permits testing whether the patterns persist beyond a narrow group of established cryptocurrencies. The **dynamic top-40 screen**, based on lagged 30-day USDT quote volume and historical eligibility, avoids assuming every candidate is continuously tradable and reduces reliance on illiquid observations. The number selected can be below 40 on a given date.

A broader universe does **not** create 50 independent observations, eliminate common crypto-market exposure, or remove retrospective candidate-selection and survivorship bias. Accordingly, Version 2 also evaluates volume-conditioned reversal, turnover-sensitive implementations, transaction costs, chronological validation, and statistical uncertainty. The expansion improves the *research design and cross-sectional coverage*; it does not itself demonstrate an investment edge.

**Key findings (20 bps per executed notional):**

- **Momentum:** Strongest relative long/short performer, with **+18.67% cumulative net return**, **+5.87% geometric annualized return**, **0.3634 Sharpe ratio**, and **−26.57% maximum drawdown**. Performance deteriorated from development to 2024 validation and under higher costs.
- **Short-term reversal:** All four implementations produced negative net returns; volume conditioning, smoothing, and altered rebalancing did not establish an economically robust reversal edge.
- **Blended portfolio:** The 50/50 momentum and enhanced reversal combination returned **−11.92% annualized**, failing to improve net outcomes.
- **Pairs trading:** BTC–ETH generated **no executed positions**; ETH–SOL produced **−8.52% cumulative net return** with only one completed episode.
- **Statistical uncertainty:** Momentum's positive estimated BTC-adjusted alpha was not statistically significant (**HAC p ≈ 0.487**); bootstrap confidence intervals for mean return and Sharpe included zero.

**Investment conclusion:** Momentum merits further investigation, but validation deterioration, transaction-cost sensitivity, statistical uncertainty, and implementation constraints do not support a robust deployable trading advantage.

The project demonstrates a hypothesis-driven Python research and evaluation workflow, including the disciplined rejection of unsupported strategies.

---

## 2. Research Objectives

The central research question is:

**Can systematic investment strategies based on momentum, volume-conditioned short-term reversal, blended signals, and conditional cointegration-based pairs trading generate economically meaningful net risk-adjusted returns in a broader, historically eligible cryptocurrency universe?**

Four hypotheses were investigated:

| Hypothesis | Research question | Historical conclusion |
|---|---|---|
| H1 — Momentum | Can 20-day cross-sectional momentum generate economically meaningful net risk-adjusted returns across a dynamically selected universe? | Positive full-period result; negative 2024 validation and insufficient statistical robustness |
| H2 — Reversal | Does short-term reversal, including volume conditioning, smoothing, and alternative rebalancing, generate positive net risk-adjusted returns? | Not supported across four tested implementations |
| H3 — Blending | Does a 50/50 combination of momentum and enhanced reversal improve risk-adjusted performance? | Not supported |
| H4 — Cointegration | Can conditional cointegration-based pairs trading generate profitable net returns? | Not supported for the tested BTC–ETH and ETH–SOL specifications |

---

## 3. Data and Research Methodology

| Component | Specification |
|---|---|
| Data source | Binance Spot historical daily OHLCV |
| Historical research period | January 2022 – December 2024 |
| Development / validation split | 2022–2023 / 2024 |
| Reported portfolio observations | 1,095 daily return observations per strategy, including inactive days |
| Candidate asset universe | 50 Binance Spot USDT cryptocurrency pairs |
| Cross-sectional investment universe | Up to 40 historically eligible assets per day, selected using trailing 30-day USDT quote volume |
| Observed universe coverage | 53,672 asset-date observations; 44,672 eligible asset-days; 36,640 selected asset-days |
| Main strategies | 20-day momentum; one-day reversal baseline; volume-conditioned reversal; three-day smoothed reversal; alternative three-day rebalancing; 50/50 blended portfolio |
| Pairs research | BTC–ETH and ETH–SOL conditional pairs; exploratory 50-asset cointegration screen, Engle–Granger, rolling hedge ratios and spread diagnostics |
| Portfolio construction | Hypothetical dollar-neutral long/short; fully invested long-only implementation sensitivity |
| Execution | Signals after day *t* UTC close; earliest execution at day *t+1* UTC open; open-to-open valuation |
| Transaction-cost scenarios | 0, 7, 20, and 40 bps per executed notional |
| Primary cost assumption | 20 bps (7 bps commission + 13 bps slippage) |
| Annualization / risk-free rate | 365 calendar days / 0% annual risk-free rate |
| Evaluation metrics | Cumulative and geometric annualized returns, volatility, Sharpe, Sortino, maximum drawdown, Calmar, chronological validation, BTC benchmark regressions with HAC errors, bootstrap uncertainty, cost sensitivity, and accounting checks |
| Final holdout data period | January 2025 – December 2026 reserved and excluded |

### Research Design

**Signal development**

Momentum uses trailing 20-day price returns. The reversal baseline uses the negative of the previous day's return. Version 2 also tests volume-conditioned reversal, three-day signal smoothing, and reduced rebalancing frequency. All cross-sectional signals use the historically selected eligible universe rather than assuming that all 50 candidates can be traded on every date. The predefined blend combines 50% momentum weights and 50% volume-conditioned, smoothed reversal weights.

**Portfolio construction**

The baseline evaluates hypothetical dollar-neutral long/short portfolios with persistent signed holdings. Fully invested long-only implementations provide a spot-compatible exposure sensitivity; their different directional risks limit direct comparisons with the baseline.

**Execution assumptions**

Signals are formed after the completed UTC bar on day *t*. Rebalancing occurs no earlier than the next daily open (*t+1*); returns are marked using subsequent opening prices. Historical eligibility and missing-price checks restrict execution and valuation to supported observations.

**Performance and statistical analysis**

Annualized compounded return is geometric, while Sharpe uses the arithmetic mean daily excess return divided by daily standard deviation, multiplied by √365. The assumed risk-free rate is zero. The research assesses benchmark-adjusted alpha with HAC standard errors, market-regime diagnostics, moving-block bootstrap confidence intervals, cost sensitivity, and rolling cointegration stability.

### Research Infrastructure and Evaluation Engine

The project implements a Python-based historical investment research workflow connecting data acquisition, feature engineering, signal development, portfolio simulation, statistical validation, and reporting.

The infrastructure comprises five components:

1. **Historical data pipeline:** Collects and validates 50 candidate Binance OHLCV series, checks historical eligibility and market coverage, and exports research datasets.
2. **Signal generation and portfolio construction:** Implements dynamic top-40 selection, momentum, reversal variants, blended targets, and rolling conditional pairs signals.
3. **Backtesting and simulation engine:** Tracks signed asset quantities, cash, marked equity, drift, turnover, and modeled transaction costs under next-open execution.
4. **Performance evaluation engine:** Computes net returns, compounded equity, risk, drawdowns, implementation comparisons, and cost sensitivities.
5. **Statistical validation and reporting:** Produces BTC regressions, regime diagnostics, bootstrap confidence intervals, cointegration assessments, integrity checks, and research reports.

The sequential notebooks separate upstream research and backtesting from downstream reporting; Notebook 07 consumes Notebook 06 results rather than rerunning simulations.

**Engineering scope:** This is a historical research and evaluation workflow, not a live-trading or production execution system. Saved checks support internal consistency, but independent fresh-kernel end-to-end reproduction remains outstanding.

---

## 4. Historical Performance

**Base scenario: 20 bps transaction costs; hypothetical long/short portfolios; January 2022–December 2024**

| Metric | Momentum | Blended | Reversal baseline | Reversal conditioned | Reversal rebalance | Reversal smoothed |
|---|---:|---:|---:|---:|---:|---:|
| Cumulative net return | +18.67% | −31.67% | −90.28% | −89.06% | −60.95% | −77.91% |
| Annualized compounded return | +5.87% | −11.92% | −54.02% | −52.18% | −26.90% | −39.55% |
| Annualized volatility | 22.83% | 13.10% | 22.55% | 14.77% | 15.57% | 14.12% |
| Sharpe ratio | 0.3634 | −0.9036 | −3.3288 | −4.9138 | −1.9342 | −3.4922 |
| Maximum drawdown | −26.57% | −34.23% | −91.20% | −89.76% | −61.51% | −78.02% |

Momentum was the only cross-sectional strategy with positive full-period net performance. All reversal variants and the blended strategy were unprofitable at the baseline cost. Differences in exposure and turnover affect comparability.

![Cumulative net returns across six V2 strategies](figures/v2_report/7_8_1_cumulative_returns.png)

*Figure 1. Full-period cumulative net returns across six strategies, using the validated Notebook 07 reporting output.*

![Risk-adjusted performance and maximum drawdown](figures/v2_report/7_8_2_risk_and_drawdown.png)

*Figure 2. Annualized Sharpe ratios and maximum drawdowns. Lower measured volatility or drawdown does not imply profitable net returns.*

### Development vs. Validation

| Momentum metric | Development (2022–2023) | Validation (2024) |
|---|---:|---:|
| Annualized compounded return | +15.10% | −10.36% |
| Sharpe ratio | +0.7341 | −0.3555 |

Momentum's annualized compounded return declined by **25.46 percentage points** in 2024 validation. No cross-sectional strategy was profitable in both periods. The 2024 segment is historical chronological validation, **not** the reserved 2025–2026 final holdout.

![Momentum development and validation CAGR comparison](figures/v2_report/momentum_development_vs_validation.png)

*Figure 3. Development versus validation CAGR; supplemental visualization constructed from the reported Notebook 07 period summaries, not a new backtest.*

### Transaction-Cost Sensitivity

| Cost assumption | Momentum cumulative net return | Momentum annualized compounded return |
|---|---:|---:|
| 0 bps | +108.96% | +27.85% |
| 7 bps | +71.42% | +19.68% |
| 20 bps | +18.67% | +5.87% |
| 40 bps | −32.61% | −12.33% |

Momentum profitability was materially sensitive to transaction costs. Zero-cost results are a simulation scenario, not an executable frictionless benchmark.

![Transaction-cost sensitivity](figures/v2_report/7_8_3_transaction_cost_sensitivity.png)

*Figure 4. Higher modeled trading costs materially weaken momentum's historical net performance; validated Notebook 07 output.*

---

## 5. Statistical Validation and Research Findings

### Momentum

Momentum generated a positive full-period net return but negative 2024 validation performance. Its BTC-adjusted annualized **arithmetic** alpha estimate was **+8.02%**, not statistically significant (**HAC p = 0.4868**).

The moving-block bootstrap (2,000 replications, 14-day blocks) estimated a **+8.30% annualized arithmetic mean** with a 95% confidence interval of **−13.25% to +30.62%**. The Sharpe ratio estimate of **0.3634** had a 95% confidence interval of **−0.5924 to +1.2756**. Both intervals include zero. These arithmetic estimates should not be confused with the +5.87% geometric annualized compounded return.

![Momentum bootstrap uncertainty](figures/v2_report/7_8_4_bootstrap_confidence_intervals.png)

*Figure 5. Bootstrap confidence intervals include zero; validated Notebook 07 output.*

**Research interpretation:** Positive full-period momentum performance does not establish robust alpha, especially given the negative validation period and transaction-cost sensitivity.

### Reversal and Blended Strategies

Version 2 evaluated the one-day reversal baseline, volume-conditioned reversal, reduced-frequency rebalancing, and smoothed reversal. All four generated negative net full-period results at 20 bps. The 50/50 momentum–enhanced-reversal blend also underperformed, despite lower measured volatility than momentum.

**Research interpretation:** Additional conditioning and signal smoothing did not rescue reversal profitability in the tested specification. Lower volatility alone does not demonstrate better economic performance.

### Cointegration and Conditional Pairs Trading

The project includes exploratory cross-asset cointegration screening across **1,225 candidate pairs** from the 50-asset universe, alongside rolling diagnostics and conditional trading tests for BTC–ETH and ETH–SOL. Of 1,225 candidate pairs, 1,224 satisfied the minimum historical screening requirement; 60 had unadjusted Engle–Granger p-values below 5%. Screening results are exploratory and require multiple-testing and stability considerations before economic interpretation.

Rolling and subperiod tests can disagree with full-sample cointegration results; their p-values should not be treated as interchangeable. High correlation does not establish cointegration, and statistical cointegration alone does not establish a tradable spread.

![Rolling cointegration diagnostics](figures/v2_report/rolling_cointegration_diagnostics.png)

*Figure 6. Rolling cointegration and hedge-ratio diagnostics extracted from Notebook 05. These are exploratory stability diagnostics, not evidence of profitable trading.*

**Conditional pairs-trading results (20 bps baseline):**

| Pair | Cumulative net return | Research finding |
|---|---:|---|
| BTC–ETH | 0.00% | No executed positions under the eligibility and entry rules |
| ETH–SOL | −8.52% | One completed trading episode; seven active position days; negative net result |

**Research decision:** Neither tested conditional pairs-trading specification provides sufficient evidence for deployment.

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

The reporting notebook consumes saved results from Notebook 06, separating simulation and performance calculation from presentation. Notebook 07 reports **10/10 research integrity checks passed** and validates **12 final exports** (seven CSV tables, four PNG figures, and one Markdown report).

**Reproducibility status:** The saved notebooks document completed historical research and reporting. A clean-environment, fresh-kernel, end-to-end reproduction has **not** been independently verified. The 2025–2026 final holdout remains excluded.

---

## 7. Research Limitations

The most important limitations are:

1. **Execution feasibility:** Hypothetical short positions cannot be implemented directly through ordinary unleveraged Binance Spot trading; the long-only variants have materially different market exposure.
2. **Trading costs and financing:** The 20 bps baseline models commission and slippage but does not fully incorporate short borrowing, financing, margin, liquidation, funding, or market impact.
3. **Statistical uncertainty:** Momentum's estimated positive BTC-adjusted alpha is not statistically significant; bootstrap confidence intervals include zero.
4. **Cointegration stability:** Full-sample, subperiod, and rolling-window tests produce mixed evidence; conditional pairs strategies were inactive or unprofitable.
5. **Portfolio comparability:** Long/short, blended, and fully invested long-only implementations have different exposure and cash characteristics; direct comparisons require care.
6. **Model and sample risk:** The retrospectively chosen 50-asset candidate set, dynamic liquidity selection, and 2022–2024 historical window may not generalize to other markets or regimes. Historical eligibility does not remove survivorship or selection bias; a BTC-only regression is not a comprehensive factor model.
7. **Research reproducibility:** Saved checks support internal consistency, but clean-environment, fresh-kernel reproduction remains outstanding.
8. **Final validation:** The reserved 2025–2026 holdout has not been evaluated, and no live performance is claimed.

These limitations guide further research and prevent premature claims of deployment readiness.

---

## 8. Future Research

Future research will build on Version 2's expanded cross-sectional evidence, negative 2024 momentum validation, and reversal and pairs-trading limitations. The following extensions are proposed; they have **not** been implemented or validated as part of Version 2.

### 8.1 Ensemble Machine Learning

Version 2 found that momentum was the only positive full-period cross-sectional strategy, but its estimated BTC-adjusted alpha was not statistically significant and its 2024 validation return was negative. Future research may test Random Forest, Gradient Boosting, stacking, voting, and blending models for conditional signal selection and allocation, with point-in-time features, walk-forward evaluation, costs, turnover, and independent holdout discipline.

**Research question:** *Can ensemble learning improve net performance and statistical robustness beyond the tested rules-based strategies?*

### 8.2 Regime-Aware Strategy Evaluation

Version 2 includes descriptive volatility and market-activity diagnostics, but they do not establish a reliable conditional trading edge. Future work may investigate whether observable volatility, trend, and liquidity regimes improve strategy selection or portfolio risk management without introducing lookahead or data-snooping bias.

**Research question:** *Can observable market regimes improve net risk-adjusted performance and the stability of relative-value signals?*

### 8.3 U.S. Small-Cap Equities

The historical data, feature, portfolio simulation, and validation workflow may be adapted to U.S. small-cap equities. This would require point-in-time constituent selection, corporate actions, delisting returns, equity factor exposures, short-borrow constraints, liquidity, and market impact.

**Research question:** *Does the framework generalize to statistically reliable, economically meaningful signals in U.S. small-cap equities?*

---

## 9. Research Conclusion

The principal finding is that **historical strategy performance must be evaluated jointly with transaction costs, statistical uncertainty, portfolio construction, and implementation feasibility**.

Momentum emerged as the strongest relative long/short candidate, while reversal, the blended strategy, and tested static or conditional pairs-trading approaches did not provide sufficient evidence to justify deployment under the evaluated specifications.

Version 2 broadened the cross-sectional opportunity set and evaluated volume-conditioned reversal and alternative implementations, but it did not establish a robust trading edge. The next research stage is to establish stronger validation and reproducibility before considering more complex predictive models or additional markets.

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
10. **Gatev, E., Goetzmann, W. N., & Rouwenhorst, K. G. (2006).** [Pairs Trading: Performance of a Relative-Value Arbitrage Rule](https://doi.org/10.1093/rfs/hhj020). *The Review of Financial Studies*. — Foundational pairs-trading methodology.

*Independent quantitative investment research. Historical simulated results are not evidence of future profitability. For research and educational purposes only.*
