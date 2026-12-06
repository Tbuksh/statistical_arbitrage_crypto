## 7.10 Conclusive Research Report

### 7.10.1 Research Objective and Hypotheses

This research evaluated whether systematic cryptocurrency trading strategies could generate profitable, risk-adjusted returns after transaction costs.

Four research hypotheses were investigated:

- **H1 — Momentum:** Cross-sectional price momentum can generate positive net portfolio returns.
- **H2 — Short-Term Reversal:** Short-term price reversal can generate positive net portfolio returns.
- **H3 — Blended Strategy:** Combining momentum and reversal can improve portfolio performance.
- **H4 — Conditional Pairs Trading:** Cointegration-based relative-value strategies can generate profitable trading opportunities.

Six cross-sectional strategy implementations were evaluated, alongside two conditional cryptocurrency pairs. Additional analyses examined BTC benchmark-adjusted performance, transaction costs, portfolio implementation, and statistical uncertainty.

### 7.10.2 Historical Data and Research Methodology

| Component | Specification |
|---|---|
| Data source | Binance Spot daily OHLCV |
| Asset universe | BTC, ETH, BNB, XRP, ADA, SOL, DOGE, LTC (USDT pairs) |
| Research period | January 2022–December 2024 |
| Development | 2022–2023 (729 daily return observations) |
| Validation | 2024 (366 daily return observations) |
| Full evaluation | 1,095 daily return observations |
| Execution | Signals after UTC close; next-day UTC open |
| Initial capital | 100,000 USDT |
| Primary implementation | Hypothetical long-short |
| Baseline transaction costs | 20 bps per traded notional (7 bps commission + 13 bps slippage) |
| Annualization | 365 days; zero risk-free rate |
| Final holdout | 2025–2026, excluded |

The research incorporated persistent portfolio holdings, transaction-cost accounting, chronological development and validation periods, and multiple performance metrics.

Historical evaluations included cumulative net returns, compounded annualized returns, volatility, Sharpe and Sortino ratios, maximum drawdown, turnover, HAC-robust BTC benchmark regressions, transaction-cost sensitivity, portfolio implementation comparisons, conditional pairs trading, and moving-block bootstrap confidence intervals.

The long-short portfolios represent hypothetical research implementations rather than directly executable Binance Spot strategies.

### 7.10.3 Historical Portfolio Performance

**Baseline Results — 20 bps Transaction Costs, 2022–2024**

| Strategy | Cumulative Net Return | CAGR | Sharpe Ratio | Maximum Drawdown |
|---|---:|---:|---:|---:|
| Momentum | +18.67% | +5.87% | +0.3634 | −26.57% |
| Blended | −31.67% | −11.92% | −0.9036 | −34.23% |
| Reversal Baseline | −90.28% | −54.02% | −3.3288 | −91.20% |
| Reversal Conditioned | −89.06% | −52.18% | −4.9138 | −89.76% |
| Rebalance Day | −60.95% | −26.90% | −1.9342 | −61.51% |
| Reversal Smoothed | −77.91% | −39.55% | −3.4922 | −78.02% |

Momentum was the only cross-sectional strategy with positive cumulative net returns over the full research period.

However, momentum's annualized compounded return declined from **+15.10% during development** to **−10.36% during validation**, representing a substantial deterioration in historical performance.

All reversal implementations generated negative full-period returns, while blending failed to improve profitability.

**Finding:** Momentum was the strongest historical candidate, but its weak validation-period performance and modest full-period Sharpe ratio limit confidence in its robustness.

### 7.10.4 Risk-Adjusted and Benchmark-Relative Performance

HAC-robust BTC benchmark regression produced the following full-period estimates:

| Strategy | Annualized Arithmetic Alpha | BTC Beta | Alpha p-value |
|---|---:|---:|---:|
| Momentum | +8.02% | +0.0073 | 0.4868 |
| Blended | −12.21% | +0.0097 | 0.0577 |
| Reversal Baseline | −76.34% | +0.0335 | <0.001 |
| Reversal Conditioned | −73.37% | +0.0202 | <0.001 |
| Rebalance Day | −30.25% | +0.0035 | 0.0004 |
| Reversal Smoothed | −49.73% | +0.0114 | <0.001 |

Momentum generated positive estimated benchmark-adjusted alpha, but it was not statistically significant at the 5% threshold.

All four reversal implementations generated statistically significant negative alpha. Blended alpha was negative but not significant at the 5% threshold.

Low estimated BTC betas indicate limited linear sensitivity to the selected benchmark, not complete market neutrality.

**Finding:** None of the evaluated strategies demonstrated statistically significant positive BTC-adjusted alpha.

### 7.10.5 Economic Robustness and Portfolio Implementation

**Transaction-Cost Sensitivity — Momentum**

| Transaction Cost | Cumulative Net Return | Sharpe Ratio |
|---|---:|---:|
| 0 bps | +108.96% | 1.1903 |
| 7 bps | +71.42% | 0.9008 |
| 20 bps | +18.67% | 0.3634 |
| 40 bps | −32.61% | −0.4617 |

Momentum's profitability deteriorated materially as transaction costs increased. Although profitable under the baseline 20 bps assumption, it became unprofitable under the 40 bps stress scenario.

**Portfolio Implementation — Momentum**

| Implementation | Cumulative Net Return | Annualized Volatility | Maximum Drawdown |
|---|---:|---:|---:|
| Hypothetical long-short | +18.67% | 22.83% | −26.57% |
| Fully invested long-only | +318.84% | 74.66% | −62.81% |

The fully invested long-only implementation generated substantially higher historical returns but also exhibited much greater volatility and deeper drawdowns.

These results reflect materially different directional exposures and portfolio construction assumptions. Higher long-only returns do not independently establish stronger statistical arbitrage performance.

**Finding:** Momentum profitability was highly sensitive to transaction costs and implementation choices, limiting its economic robustness.

### 7.10.6 Conditional Pairs Trading and Statistical Uncertainty

**Conditional Pairs-Trading Results**

| Pair | Completed Trading Episodes | Cumulative Net Return | Sharpe Ratio |
|---|---:|---:|---:|
| BTC–ETH | 0 | 0.00% | Undefined |
| ETH–SOL | 1 | −8.52% | −1.0188 |

BTC–ETH generated no executed positions. Its zero return therefore reflects inactivity rather than demonstrated break-even trading performance.

ETH–SOL completed one trading episode across seven active position days, producing a negative cumulative net return after transaction costs.

The limited number of completed trading episodes prevents reliable conclusions about broader pairs-trading profitability.

**Statistical Uncertainty — Momentum**

The moving-block bootstrap used 2,000 replications and blocks of 14 consecutive daily observations.

| Metric | Observed Estimate | 95% Confidence Interval |
|---|---:|---|
| Annualized arithmetic mean return | +8.30% | [−13.25%, +30.62%] |
| Annualized Sharpe ratio | 0.3634 | [−0.5924, +1.2756] |

Both confidence intervals include zero.

The annualized arithmetic mean return of +8.30% is distinct from the compounded annualized return of +5.87%.

**Finding:** Conditional pairs trading did not demonstrate profitable historical performance, while momentum's statistical uncertainty remained substantial.

### 7.10.7 Research Limitations

1. **Historical evidence:** Results are limited to 2022–2024 and may not generalize to future market conditions.
2. **Validation deterioration:** Momentum's positive development-period performance did not persist during the 2024 validation period.
3. **Statistical reliability:** Positive full-period momentum returns were not supported by statistically significant positive BTC-adjusted alpha or bootstrap confidence intervals excluding zero.
4. **Execution assumptions:** Modeled transaction costs may not fully capture market impact, liquidity constraints, changing spreads, or execution delays.
5. **Short-selling feasibility:** Hypothetical long-short portfolios do not incorporate all borrowing, financing, margin, and operational requirements.
6. **Market exposure:** Fully invested long-only portfolios introduce directional cryptocurrency exposure and are not equivalent to market-neutral statistical arbitrage.
7. **Pairs-trading evidence:** Limited executed trading activity restricts conclusions about the profitability and repeatability of conditional relative-value strategies.
8. **Selection and benchmark risk:** Strategy selection, multiple testing, and reliance on a single BTC benchmark may leave important biases or risk exposures unaccounted for.
9. **Reproducibility:** The final reporting audit established internal consistency, but independent fresh-kernel reproduction and separate backtesting-engine verification remain outstanding.
10. **Final holdout:** The reserved 2025–2026 period remains excluded and has not been evaluated.

These limitations prevent the historical findings from being interpreted as proof of a consistently profitable or fully executable trading strategy.

### 7.10.8 Final Hypothesis Assessment

| Hypothesis | Historical Evidence | Assessment |
|---|---|---|
| H1 — Momentum | Positive full-period net returns, negative validation-period CAGR, no significant positive alpha | Descriptive full-period profitability; robust edge not established |
| H2 — Short-Term Reversal | All four variants generated negative full-period returns and Sharpe ratios | Not supported under tested specifications |
| H3 — Blended Strategy | Negative cumulative and compounded returns despite lower volatility | Not supported under tested specification |
| H4 — Conditional Pairs Trading | No BTC–ETH executions; one losing ETH–SOL trading episode | Insufficient evidence of profitable trading opportunities |

### 7.10.9 Research Integrity

The final historical reporting audit passed **10 of 10 checks**, covering strategy and period completeness, BTC benchmark regression results, transaction-cost scenarios, implementation coverage, baseline reconciliation, pairs-trading reporting, bootstrap consistency, figure exports, and historical data integrity.

This confirms internal reporting consistency within the tested checks, not independent verification of the underlying backtesting engine or full research reproducibility.

### Final Research Conclusion

**Momentum was the strongest historical candidate among the evaluated cryptocurrency strategies.**

Under the baseline hypothetical long-short implementation, momentum generated:

- **+18.67%** cumulative net return.
- **+5.87%** compounded annualized return.
- **0.3634** annualized Sharpe ratio.
- **−26.57%** maximum drawdown.

However, momentum generated a negative compounded return during the 2024 validation period, became unprofitable under the 40 bps transaction-cost scenario, did not demonstrate statistically significant positive BTC-adjusted alpha, and produced bootstrap confidence intervals that included zero.

All reversal variants and the blended strategy generated negative full-period net returns. Conditional pairs trading did not provide sufficient profitable trading evidence.

**Overall conclusion:** Momentum demonstrated positive full-period historical profitability under the baseline research assumptions, but the analysis did not establish a statistically reliable, economically robust, and fully executable cryptocurrency statistical arbitrage strategy.

The findings support further independent investigation rather than immediate investment deployment.

The reserved 2025–2026 final holdout remains excluded.
