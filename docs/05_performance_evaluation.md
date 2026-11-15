# Chapter 5 — Performance Evaluation and Research Findings

> **Research status:** Complete evaluation framework; all empirical results, hypothesis decisions, and final findings remain pending.

## 5.1 Introduction

A statistically predictive signal is not necessarily an economically attractive strategy. This chapter defines how momentum, mean-reversion, and blended cryptocurrency portfolios will be evaluated using common performance conventions. The central comparison is whether the blended portfolio improves **net risk-adjusted performance** relative to both standalone strategies, without relying on greater leverage or favorable final-test selection.

The evaluation will distinguish gross from net returns, development from final-test observations, and descriptive differences from statistically supported conclusions.

## 5.2 Performance Evaluation Metrics

### 5.2.1 Total and Annualized Returns

For initial equity $E_0$ and ending equity $E_T$, total return is:

$$
R_{\mathrm{total}}=\frac{E_T}{E_0}-1
$$

For $T$ daily observations and a 365-day convention, geometric annualized return is:

$$
R_{\mathrm{annualized}}=\left(\frac{E_T}{E_0}\right)^{365/T}-1
$$

The geometric formula requires positive initial and ending equity. Sample length, observation frequency, and the treatment of deposits or withdrawals will be stated with the results.

### 5.2.2 Gross and Net Returns

Gross performance excludes trading and financing costs; net performance deducts the costs specified in Chapter 4. Both will be reported. A strategy whose apparent advantage disappears after costs will not be described as economically profitable.

### 5.2.3 Annualized Volatility

For daily portfolio return standard deviation $\sigma_{\mathrm{daily}}$:

$$
\sigma_{\mathrm{annualized}}=\sigma_{\mathrm{daily}}\sqrt{365}
$$

This standard square-root convention is a baseline; it may be imperfect when returns are serially correlated or volatility is time-varying.

### 5.2.4 Sharpe Ratio and Risk-Adjusted Performance

Using daily excess returns $x_t=r_{p,t}-r_{f,t}$, a baseline annualized Sharpe ratio is:

$$
\mathrm{Sharpe}=\frac{\overline{x}}{s_x}\sqrt{365}
$$

where $s_x$ is the sample standard deviation of daily excess returns. The notebook currently uses a zero-risk-free-rate baseline; any alternative risk-free-rate convention will be stated and applied consistently. Serial correlation and non-normal returns can affect the reliability of conventional Sharpe comparisons.

### 5.2.5 Maximum Drawdown

For equity $E_t$, drawdown at time $t$ is:

$$
DD_t=\frac{E_t}{\max_{0\leq s\leq t}E_s}-1
$$

The most negative drawdown is:

$$
\mathrm{MDD}=\min_t DD_t
$$

The magnitude of maximum drawdown may also be reported as $|\mathrm{MDD}|$. Drawdown helps describe historical downside risk but does not capture every tail or liquidity risk.

### 5.2.6 Alpha and Beta Relative to a Cryptocurrency Benchmark

A single-benchmark excess-return regression is:

$$
r_{p,t}-r_{f,t}=\alpha+\beta(r_{m,t}-r_{f,t})+\varepsilon_t
$$

The selected cryptocurrency benchmark, return frequency, and estimation method will be disclosed. Beta represents sensitivity to benchmark returns; alpha is the estimated intercept conditional on the specified model. Positive alpha alone does not establish statistically significant abnormal performance.

### 5.2.7 Portfolio Turnover and Transaction Costs

Turnover will be evaluated using executed traded notional relative to portfolio equity under a documented denominator convention. Gross and net returns will be reconciled to modeled commissions, slippage, and applicable carrying costs. Particular attention will be given to high-turnover reversal signals.

### 5.2.8 Gross and Net Portfolio Exposure

Gross exposure measures absolute long/short allocation, while net exposure measures signed directional allocation. Both will be reported to identify whether apparent performance differences reflect changes in leverage or market sensitivity rather than signal quality.

### 5.2.9 Strategy Correlation and Diversification

Momentum and reversal return correlations will be examined alongside individual volatilities and portfolio weights. A lower correlation may reduce variance but does not guarantee higher net Sharpe ratio. Correlation stability across regimes will also be considered.

## 5.3 Momentum Strategy — Empirical Results

### 5.3.1 Return Predictability Findings

The analysis will examine whether historical cryptocurrency returns predict subsequent returns across predefined lookback and holding periods. The findings will distinguish signal-level predictive evidence from strategy-level returns.

**Results pending:** Signal coefficients or conditional return estimates, sample sizes, uncertainty measures, and supporting charts.

### 5.3.2 Gross and Net Strategy Performance

Momentum performance will be compared before and after transaction costs. Results will identify whether any gross advantage survives realistic modeled implementation.

**Results pending:** Gross/net cumulative returns, annualized returns, and cost attribution.

### 5.3.3 Risk-Adjusted Performance

Volatility, Sharpe ratio, maximum drawdown, and benchmark sensitivity will be evaluated. Strong raw returns with disproportionate risk will not be treated as conclusive evidence of an attractive strategy.

**Results pending:** Performance table and drawdown plot.

### 5.3.4 Investment-Horizon and Market-Condition Effects

Momentum performance may vary with signal horizon, liquidity, and volatility regime. The analysis will distinguish planned comparisons from exploratory findings.

**Results pending:** Horizon and regime comparisons.

## 5.4 Mean-Reversion Strategy — Empirical Results

### 5.4.1 Reversal Predictability Findings

The research will examine whether selected return or relative-value deviations predict subsequent reversal. Where pairs trading is implemented, the analysis will also document the stability of the estimated relationship.

**Results pending:** Reversal evidence and associated uncertainty estimates.

### 5.4.2 Gross and Net Strategy Performance

Reversal backtests will be evaluated using the same accounting and cost assumptions as momentum. The impact of frequent trading will be shown explicitly.

**Results pending:** Gross/net performance and cost attribution.

### 5.4.3 Risk-Adjusted Performance

Volatility, Sharpe ratio, drawdowns, and benchmark sensitivity will be assessed to determine whether reversal provides a distinct investment profile.

**Results pending:** Risk-adjusted metrics and drawdown analysis.

### 5.4.4 Liquidity, Volatility, and Market-Condition Effects

The analysis will investigate whether reversal differs across observable liquidity and volatility conditions. Claims about forced liquidations or uninformed trading will require suitable supporting data.

**Results pending:** Conditional performance tables and charts.

## 5.5 Blended Portfolio — Empirical Results

### 5.5.1 Portfolio Weighting and Strategy Contributions

The blended portfolio will use predefined allocations, beginning with a transparent equal-weight benchmark and potentially extending to development-period inverse-volatility weights. Final asset-level holdings, netted trades, and implementation costs will be calculated consistently.

**Results pending:** Weights, holdings, and contribution analysis.

### 5.5.2 Blended Portfolio Returns and Volatility

The blend will be evaluated using the same return and volatility conventions as the standalone strategies. The analysis will assess whether changes in risk and return support a portfolio-level benefit.

**Results pending:** Gross/net returns and annualized volatility.

### 5.5.3 Strategy Correlation and Diversification Benefits

Return correlations and covariance contributions will be examined to understand whether the strategies offer complementary exposures. Reduced volatility without adequate expected return will not be treated as automatic improvement.

**Results pending:** Correlations and diversification decomposition.

### 5.5.4 Risk-Adjusted Performance and Drawdowns

The blended portfolio's Sharpe ratio, maximum drawdown, and benchmark-adjusted performance will be compared with the standalone strategies.

**Results pending:** Risk-adjusted performance and drawdown charts.

### 5.5.5 Comparison Against Standalone Strategies

The central evaluation asks whether the blend outperforms **both** standalone strategies in net risk-adjusted terms under comparable assumptions. Comparisons will account for leverage, costs, and statistical uncertainty.

**Results pending:** Comparative evidence and interpretation.

## 5.6 Comparative Performance Analysis

### 5.6.1 Momentum vs. Mean Reversion vs. Blended Portfolio

| Metric | Momentum | Mean Reversion | Blended |
|---|---|---|---|
| Annualized gross return | Pending | Pending | Pending |
| Annualized net return | Pending | Pending | Pending |
| Annualized volatility | Pending | Pending | Pending |
| Net Sharpe ratio | Pending | Pending | Pending |
| Maximum drawdown | Pending | Pending | Pending |
| Alpha | Pending | Pending | Pending |
| Beta | Pending | Pending | Pending |
| Portfolio turnover | Pending | Pending | Pending |
| Transaction costs | Pending | Pending | Pending |
| Gross exposure | Pending | Pending | Pending |

The table will specify sample period, return frequency, benchmark, cost assumptions, and whether results are unconstrained or normalized.

### 5.6.2 Gross vs. Net Performance

Gross and net returns will be reconciled to modeled transaction and financing costs. A large gross-net gap will be interpreted as a warning about economic implementability.

### 5.6.3 Risk-Normalized Strategy Comparisons

The research will compare strategies under common exposure or risk conventions where appropriate. Normalized results will be clearly separated from the course's original unconstrained backtests.

### 5.6.4 Performance Across Market Regimes

High/low volatility and other predefined conditions will be evaluated to understand regime dependence. Small regime samples will be treated cautiously.

### 5.6.5 Out-of-Sample Performance and Robustness

The locked January 2025–October 2026 period will be evaluated after the strategy specifications are fixed. Sensitivity tests will not be used to retroactively select a winner from final-test data.

## 5.7 Research Hypothesis Evaluation

### 5.7.1 H1 — Momentum Return Predictability

The study will test whether prespecified momentum signals predict subsequent returns. **Decision pending empirical evidence.**

### 5.7.2 H2 — Mean-Reversion Return Predictability

The study will test whether prespecified reversal signals predict subsequent returns. **Decision pending empirical evidence.**

### 5.7.3 H3 — Blended Portfolio Risk-Adjusted Performance

The study will test whether the blend achieves a higher population net Sharpe ratio than **both** standalone strategies, using a suitable inference method for dependent financial returns. **Decision pending empirical evidence.**

### 5.7.4 Statistical Significance and Economic Interpretation

The analysis will distinguish estimated effects from uncertainty, account for serial dependence where relevant, and consider the effects of multiple comparisons. A strategy can be statistically predictive yet economically unattractive after costs. The final statistical procedure will be specified before final testing.

## 5.8 Answers to Research Questions

### 5.8.1 RQ1 — Momentum Predictability

Does momentum predict subsequent cryptocurrency returns across selected horizons? **Answer pending.**

### 5.8.2 RQ2 — Mean-Reversion Predictability

Do selected return or relative-value patterns exhibit reversal? **Answer pending.**

### 5.8.3 RQ3 — Standalone Strategy Profitability

Do momentum and reversal strategies generate economically meaningful net returns? **Answer pending.**

### 5.8.4 RQ4 — Blended Portfolio Performance

Does blending improve net risk-adjusted performance relative to each standalone strategy? **Answer pending.**

### 5.8.5 RQ5 — Robustness Across Market Conditions

How stable are the strategies across horizons, volatility regimes, and out-of-sample observations? **Answer pending.**

## 5.9 Research Limitations and Practical Implications

### 5.9.1 Model and Data Limitations

Missing data, asset-selection bias, parameter instability, and market-structure changes may affect inference. The study will identify limitations that remain after preprocessing and validation.

### 5.9.2 Trading and Execution Limitations

Modeled transaction costs and idealized fills are not proof of live execution feasibility. Borrowing, funding, market depth, and exchange risk may materially change implementable returns.

### 5.9.3 Implications for Quantitative Portfolio Management

The study aims to clarify whether momentum and reversal provide distinct sources of risk and return, and whether a transparent combination improves portfolio outcomes. Practical implications will depend on verified empirical findings.

### 5.9.4 Opportunities for Future Research

Possible extensions include intraday data, derivatives funding, market-depth modeling, dynamic risk allocation, additional predictive variables, and broader cross-asset comparisons. These are future directions, not completed experiments.

## 5.10 Conclusion

This chapter defines how the momentum, mean-reversion, and blended strategies will be compared. Final conclusions will be added only after validated empirical testing. No claim of strategy profitability or blended superiority is made in advance.
