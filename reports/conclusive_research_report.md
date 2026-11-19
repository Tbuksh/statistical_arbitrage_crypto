## 7.10 Conclusive Research Report

### 7.10.1 Research Objective and Hypotheses

The objective of this research was to evaluate whether momentum, short-term reversal, and cointegration-based pairs-trading strategies could generate profitable, risk-adjusted returns in cryptocurrency markets after accounting for transaction costs.

The research investigated three primary hypotheses:

- **H1 — Momentum:** Historical cryptocurrency price momentum can generate positive net portfolio returns.
- **H2 — Short-Term Reversal:** Short-term price reversals can generate positive net portfolio returns.
- **H3 — Pairs Trading:** Cointegration-based relative-value relationships can generate profitable trading opportunities.

The study also evaluated whether observed profitability remained economically meaningful under alternative execution costs, portfolio implementations, and market conditions.

### 7.10.2 Historical Data and Research Methodology

The research examined eight Binance Spot cryptocurrency pairs quoted in USDT:

BTC, ETH, BNB, XRP, ADA, SOL, DOGE, and LTC.

The historical research period covered January 1, 2022, through December 31, 2024.

The sample was divided into:

- **Development:** 2022–2023.
- **Validation:** 2024.

The 2025–2026 final holdout was excluded from the analysis.

The research used historical OHLCV market data, eligibility controls, and lagged trading signals to evaluate three cross-sectional strategies:

1. Momentum.
2. Short-term reversal.
3. Blended momentum and reversal.

A separate conditional pairs-trading analysis examined BTC–ETH and ETH–SOL.

Portfolio performance was evaluated using a daily backtesting framework with persistent holdings, transaction-cost accounting, and next-day execution assumptions.

The primary hypothetical long-short backtests used an initial portfolio value of 100,000 USDT and a baseline execution cost of 20 basis points per traded notional, consisting of 7 basis points of commission and 13 basis points of slippage.

The performance evaluation included cumulative return, annualized compounded return, annualized volatility, Sharpe ratio, Sortino ratio, maximum drawdown, Calmar ratio, turnover, and transaction costs.

BTC benchmark regression, implementation sensitivity, market-regime diagnostics, and bootstrap confidence intervals provided additional evidence.

The long-short portfolios were hypothetical research implementations and should not be interpreted as directly executable Binance Spot strategies.

### 7.10.3 Historical Portfolio Performance

The full-period baseline results were:

| Metric | Momentum | Reversal | Blended |
|---|---:|---:|---:|
| Cumulative net return | 52.18% | -97.02% | -66.98% |
| Annualized compounded return | 15.02% | -69.00% | -30.88% |
| Annualized volatility | 29.73% | 27.53% | 14.77% |
| Sharpe ratio | 0.6161 | -4.1062 | -2.4256 |
| Sortino ratio | 1.0888 | -4.6215 | -3.2025 |
| Maximum drawdown | -38.45% | -97.13% | -69.92% |

**Momentum**

Momentum was the only primary strategy to generate positive cumulative net returns under the baseline hypothetical long-short implementation.

It generated a cumulative net return of 20.00% during development and 26.81% during validation.

Although the strategy remained profitable in both periods, its maximum drawdown of 38.45% and Sharpe ratio of 0.6161 indicated meaningful risk relative to realized returns.

**Short-Term Reversal**

Reversal generated substantial losses during both development and validation.

Its full-period cumulative net return was -97.02%, indicating that the tested reversal specification was economically unsuccessful.

**Blended Strategy**

The blended strategy generated a cumulative net loss of 66.98%.

Combining momentum and reversal reduced portfolio volatility relative to momentum alone but did not produce positive compounded returns.

**Finding**

Momentum was the strongest historical candidate among the three primary strategies. Reversal and the blended strategy were not supported by the observed net portfolio performance.

### 7.10.4 Risk-Adjusted and Benchmark-Relative Performance

The BTC benchmark regression evaluated the strategies' estimated linear market exposure and benchmark-adjusted performance.

| Metric | Momentum | Reversal | Blended |
|---|---:|---:|---:|
| Annualized arithmetic alpha | 16.19% | -112.13% | -36.45% |
| BTC beta | 0.0558 | -0.0241 | 0.0162 |
| Alpha p-value | 0.3441 | <0.000001 | 0.000003 |

Momentum generated positive estimated alpha, but its p-value of 0.3441 exceeded the 5% significance threshold.

Therefore, the regression did not establish statistically significant positive BTC-adjusted alpha.

Reversal and blended strategies generated statistically significant negative alpha estimates.

The estimated BTC betas were relatively small, but the single-factor model did not establish complete market neutrality or independence from broader cryptocurrency risk factors.

**Finding**

Positive realized momentum returns did not translate into statistically established positive benchmark-adjusted alpha.

### 7.10.5 Economic Robustness and Portfolio Implementation

**Transaction-Cost Sensitivity**

Momentum generated the following cumulative net returns under alternative execution-cost assumptions:

| Cost assumption | Momentum cumulative return |
|---|---:|
| 0 basis points | 168.24% |
| 7 basis points | 119.97% |
| 20 basis points | 52.18% |
| 40 basis points | -13.67% |

Momentum remained profitable at the baseline 20-basis-point assumption but became unprofitable under the 40-basis-point stress scenario.

Reversal remained unprofitable even without transaction costs. The blended strategy generated positive cumulative returns only under the zero-cost scenario.

These findings demonstrate that execution costs materially affected economic performance.

**Portfolio Implementation**

Momentum was also evaluated under alternative portfolio constructions:

| Implementation | Cumulative net return | Maximum drawdown |
|---|---:|---:|
| Hypothetical long-short | 52.18% | -38.45% |
| Fully invested long-only | 688.79% | -61.89% |
| Cash-preserving long-only | 248.83% | -35.94% |

All three momentum implementations generated positive historical net returns.

However, the long-only implementations changed capital allocation and directional market exposure. Their higher returns therefore do not independently demonstrate stronger statistical arbitrage signals.

The fully invested long-only implementation also experienced substantially greater volatility and downside risk.

**Finding**

Momentum demonstrated historical profitability under several tested assumptions, but its performance was sensitive to transaction costs and portfolio construction.

### 7.10.6 Pairs Trading, Market Regimes, and Statistical Uncertainty

**Conditional Pairs Trading**

The BTC–ETH strategy generated no executed positions and therefore produced zero cumulative return.

The ETH–SOL strategy generated a cumulative net loss of 8.52%, with a Sharpe ratio of -1.0188.

Neither pair demonstrated convincing evidence of profitable historical trading under the tested specifications.

**Market-Regime Analysis**

Momentum generated positive conditional annualized arithmetic mean returns across both volatility and trading-activity regimes.

| Market regime | Annualized arithmetic mean | Sharpe ratio |
|---|---:|---:|
| High volatility | 13.02% | 0.3537 |
| Low volatility | 38.60% | 1.2495 |
| High trading activity | 15.39% | 0.4460 |
| Low trading activity | 55.72% | 1.8169 |

The stronger conditional results in lower-volatility and lower-activity environments suggest that historical market conditions influenced momentum performance.

However, these descriptive comparisons do not establish statistical significance, causality, or an independently profitable regime-switching strategy.

**Statistical Uncertainty**

A moving-block bootstrap with 2,000 replications and 14-observation blocks estimated the following 95% confidence intervals:

| Momentum statistic | Observed | 95% confidence interval |
|---|---:|---:|
| Annualized arithmetic mean return | 18.31% | -15.07% to 58.22% |
| Annualized Sharpe ratio | 0.6161 | -0.5817 to 1.7321 |

Both confidence intervals included zero.

The bootstrap analysis therefore did not establish statistically reliable positive expected performance under its assumptions.

**Finding**

Pairs trading did not demonstrate profitability, momentum performance varied across historical market conditions, and statistical uncertainty remained substantial.

### 7.10.7 Research Limitations

The findings are subject to several limitations:

1. **Historical sample:** Results cover 2022–2024 and may not generalize to future market conditions.

2. **Statistical uncertainty:** Positive historical momentum performance was not supported by confidence intervals excluding zero or statistically significant positive BTC-adjusted alpha.

3. **Transaction costs:** Modeled execution costs may not capture actual order-book depth, dynamic spreads, market impact, or execution delays.

4. **Short-selling feasibility:** The primary long-short backtests are hypothetical and do not include all borrowing, financing, margin, or operational requirements.

5. **Market exposure:** Long-only results may reflect directional cryptocurrency market exposure rather than market-neutral statistical arbitrage.

6. **Pairs-trading evidence:** The tested pairs produced insufficient profitable trading activity to support a reliable relative-value strategy.

7. **Regime analysis:** Conditional regime comparisons were descriptive and were not independently validated as predictive trading rules.

8. **Model and strategy selection:** Historical comparisons and bootstrap intervals do not eliminate selection bias or multiple-testing concerns.

9. **Benchmark limitations:** A single BTC factor does not capture every relevant cryptocurrency risk exposure.

10. **Final holdout:** The 2025–2026 period remains excluded and has not been used to establish out-of-sample performance.

These limitations prevent the historical findings from being interpreted as proof of a consistently profitable or fully executable trading strategy.

### 7.10.8 Final Hypothesis Assessment

| Hypothesis | Historical evidence | Assessment |
|---|---|---|
| H1 — Momentum | Positive net returns in development and validation; positive full-period Sharpe ratio | Supported descriptively, but statistical and economic robustness remain insufficient |
| H2 — Short-term reversal | Negative net returns and Sharpe ratios | Not supported under the tested specification |
| H3 — Cointegration-based pairs trading | No executed BTC–ETH positions; negative ETH–SOL performance | Not supported by sufficient profitable trading evidence |

### Final Research Conclusion

The research evaluated whether momentum, short-term reversal, and cointegration-based pairs-trading strategies could generate profitable, risk-adjusted cryptocurrency returns after transaction costs.

**Momentum was the strongest historical candidate.**

Under the baseline hypothetical long-short implementation, momentum generated a cumulative net return of 52.18%, an annualized compounded return of 15.02%, and a Sharpe ratio of 0.6161.

However, the strategy experienced substantial drawdowns, became unprofitable under the 40-basis-point transaction-cost scenario, and did not demonstrate statistically significant positive BTC-adjusted alpha.

The bootstrap confidence intervals also included zero, indicating substantial uncertainty around positive expected performance.

Short-term reversal and blended strategies generated negative historical net returns, while the tested cointegration-based pairs did not demonstrate sufficient profitable trading activity.

**The central research objective was therefore answered with a qualified result: momentum demonstrated positive realized historical profitability under the baseline assumptions, but the research did not establish a statistically reliable, economically robust, and fully executable cryptocurrency statistical arbitrage strategy.**

The results identify momentum as a candidate for further independent validation rather than a confirmed investment opportunity.

The 2025–2026 final holdout remains excluded from this report.
