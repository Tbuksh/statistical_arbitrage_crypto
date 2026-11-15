# Chapter 4 — Backtesting and Empirical Validation

> **Research status:** Backtesting framework and accounting assumptions documented. Empirical strategy validation remains pending.

## 4.1 Introduction

Backtesting provides a systematic way to evaluate how predefined trading strategies would have performed under historical market conditions. This research will test momentum, mean-reversion, and blended cryptocurrency strategies using consistent accounting, execution, and validation assumptions. Backtested performance is hypothetical, not evidence of realized order execution or guaranteed future returns.

## 4.2 Backtesting Research Framework

### 4.2.1 Historical Data and Sample Period

The baseline uses historical cryptocurrency prices and volumes collected and prepared under Chapter 2. Observations will use consistent UTC timestamps, with checks for invalid prices, duplicates, missing records, and changing asset availability. Daily data will be the initial frequency; intraday hypotheses require appropriately granular observations.

### 4.2.2 Development, Validation, and Final-Test Periods

Strategy design and selection will use development-period information. The planned January 2025–October 2026 period is reserved for final out-of-sample testing. The precise development/validation boundaries and their relationship to the proposed chronological 80/20 split will be reconciled in Chapter 2 before testing. The final test will not be used repeatedly to revise strategy rules or portfolio weights.

### 4.2.3 Unconstrained Backtesting Framework

The Wall Street Quants project recommends beginning with an unconstrained backtest. That sequence will be retained, and the exact course mechanics will be checked against the relevant lecture before implementation. Additional exposure normalization and risk constraints will be labeled as separate extensions rather than represented as part of the original course method.

### 4.2.4 Normalized Portfolio Comparison Framework

The existing backtesting notebook also uses a normalized **100%-gross exposure** accounting baseline. Gross and net portfolio exposure are defined by:

$$
G_t=\sum_{i=1}^{N}|w_{i,t}|
$$

$$
N_t=\sum_{i=1}^{N}w_{i,t}
$$

where $w_{i,t}$ denotes a signed asset weight. The normalized baseline targets $G_t=1$ at the specified rebalancing boundary, subject to accounting conventions. This is a controlled comparison framework and is not equivalent to the course's unconstrained approach.

### 4.2.5 Strategy Parameters and Look-Ahead Bias Prevention

All signals and estimated parameters must use information available when the corresponding decision is made. No future return, future volatility estimate, or revised observation may enter a historical signal. Selection is restricted to development data, with the final-test specification fixed in advance.

## 4.3 Portfolio Accounting Framework

### 4.3.1 Initial Capital and Portfolio Equity

The existing notebook uses hypothetical starting equity of:

$$
E_0=\$100{,}000
$$

Equity changes with market profit and loss, transaction costs, and any modeled financing or funding. The initial amount is an accounting convention, not a claim of actual invested capital.

### 4.3.2 Long and Short Position Accounting

Long holdings have positive signed dollar value and short holdings negative value. A position's signed weight is:

$$
w_{i,t}=\frac{V_{i,t}}{E_t}
$$

where $V_{i,t}$ is signed dollar exposure and $E_t$ is portfolio equity at the same accounting boundary. Short feasibility and financing are separate assumptions.

### 4.3.3 Gross and Net Portfolio Exposure

Gross exposure measures total absolute risk allocation; net exposure measures directional dollar exposure. A dollar-neutral portfolio ($N_t=0$) can retain benchmark beta, sector concentrations, and nonlinear risks. Both exposures will be recorded over time.

### 4.3.4 Market Profit and Loss

For simple asset return $r_{i,t}$ over interval $t$, the market profit and loss attributable to positions held **before** that interval is:

$$
\mathrm{PnL}^{\mathrm{market}}_t=\sum_i V_{i,t-1}r_{i,t}
$$

The index convention is that $V_{i,t-1}$ represents holdings established before interval $t$. A signal observed at the end of interval $t$ cannot earn that interval's return.

### 4.3.5 Portfolio Rebalancing and Turnover

Traded notional is the sum of absolute changes in holdings:

$$
T_t=\sum_i|\Delta V_{i,t}|
$$

For example, moving from a $10,000 long position to a $10,000 short position involves $20,000 of traded notional. Position drift, equity changes, and the timing of cost deductions must be handled consistently when calculating target trades.

### 4.3.6 Financing, Borrowing, and Funding Assumptions

Short borrow costs, leverage financing, and perpetual-futures funding are not the same as entry/exit transaction costs. They will be modeled only when the relevant instrument and data support them, or otherwise explicitly treated as assumptions. A zero assumed cost is not evidence of free financing.

## 4.4 Transaction Costs and Execution Assumptions

### 4.4.1 Market-Order Commissions and Slippage

The course specifies **7 basis points commission plus 13 basis points slippage** for market orders:

$$
c_{\mathrm{market}}=0.0007+0.0013=0.002
$$

This is **20 basis points per executed traded notional**, not automatically the cost of an entire round trip.

### 4.4.2 Limit-Order Costs and Fill Assumptions

The course specifies **7 basis points commission** for limit orders:

$$
c_{\mathrm{limit}}=0.0007
$$

This assumption does not guarantee that limit orders fill. A credible limit-order backtest must address non-execution, adverse selection, and any relevant market data limitations.

### 4.4.3 Transaction Costs on Traded Notional

Under the baseline market-order assumption:

$$
C_t=0.002\sum_i|\Delta V_{i,t}|
$$

Both legs of a relative-value trade incur costs. Opening, closing, and reversing positions are charged on the executed changes in notional. Costs will not be estimated simply by counting signals.

### 4.4.4 Signal Timing and Next-Interval Execution

The notebook's idealized accounting sequence is: (1) apply the interval's returns to existing positions; (2) account for financing/funding; (3) determine new targets using newly available information; (4) apply costs to trades; and (5) carry updated positions into the next interval. This prevents look-ahead return attribution but does **not** prove that historical boundary prices were executable.

### 4.4.5 Liquidity and Execution Limitations

A fixed cost rate cannot capture time-varying spreads, market depth, order size, latency, exchange outages, or changing liquidity. Backtested net returns will be interpreted in light of these omissions. Actual execution feasibility requires more granular data.

## 4.5 Backtesting Implementation

### 4.5.1 Momentum Strategy Backtest

Predefined momentum signals will generate historical positions with documented lookback, holding, and sizing rules. The backtest will record gross and net returns, exposure, turnover, and trading costs. The final signal specifications will be selected from development data.

### 4.5.2 Mean-Reversion Strategy Backtest

Reversal signals will be evaluated using the same accounting and cost conventions. Any pairs-trading extension must additionally validate hedge ratios, spread behavior, and feasibility of both legs.

### 4.5.3 Blended Portfolio Backtest

Momentum and reversal positions will be combined according to predefined strategy weights. If both strategies trade the same asset, signed target positions will be netted before estimating actual portfolio turnover and costs. A simple average of separately costed strategy returns is not necessarily equivalent to the net return of an executable combined portfolio.

### 4.5.4 Consistent Capital and Exposure Comparisons

Standalone and blended strategies will be compared under consistent assumptions. Unconstrained results and normalized 100%-gross results will be reported separately. Any risk-normalized comparison will specify how leverage and volatility are adjusted.

### 4.5.5 Portfolio Accounting Verification

Synthetic tests will validate long/short profit and loss, entry/exit costs, position reversals, financing, funding, signal timing, and equity reconciliation. The notebook's illustrative BTC/ETH example is an accounting demonstration, not evidence of a profitable trading strategy. The existing synthetic round-trip assertion must be reconciled with post-cost equity sizing before relying on the tests.

## 4.6 Backtesting Validation and Robustness

### 4.6.1 Synthetic Accounting and Unit Tests

Accounting tests must pass before empirical results are accepted. Expected cash flows, traded notionals, and cost deductions will be reconciled independently. Synthetic examples are verification tools rather than investment findings.

### 4.6.2 Chronological Out-of-Sample Validation

Development observations will be used to specify and select models. The reserved January 2025–October 2026 sample will be used for final evaluation only after parameters, costs, and weighting rules are fixed. If final-test results motivate further redesign, the subsequent analysis must be identified as exploratory rather than independent confirmation.

### 4.6.3 Transaction-Cost Sensitivity

Net performance will be examined under alternative plausible cost assumptions to assess whether the apparent strategy advantage depends on an optimistic implementation estimate. High-turnover strategies deserve particular attention.

### 4.6.4 Investment-Horizon Sensitivity

Performance will be assessed across neighboring lookback and holding-period choices selected without using the final-test period. Sharp dependence on a single parameter combination will be reported as a robustness concern.

### 4.6.5 Volatility and Market-Regime Analysis

High- and low-volatility regimes may affect momentum, reversal, and their correlation. Regimes will be defined using information available at the decision time. Performance differences will be interpreted in light of sample size and possible regime instability.

### 4.6.6 Overfitting, Data Leakage, and Survivorship Bias

The research will document measures taken to limit repeated parameter searches, future-information leakage, and exclusion of historically eligible but subsequently inactive assets. Remaining data limitations will be acknowledged rather than treated as fully resolved.

## 4.7 Reproducibility and Research Integrity

### 4.7.1 Data and Model Versioning

Data sources, extraction dates, code versions, and configurations will be documented. Reproducible results require consistent asset eligibility, timestamp handling, and input transformations.

### 4.7.2 Backtesting Assumptions and Configuration

Initial equity, return frequency, costs, financing assumptions, portfolio constraints, signal timing, and rebalancing rules will be stored in explicit configurations.

### 4.7.3 Reproducible Portfolio Accounting

The engine will record equity, holdings, exposure, market profit and loss, turnover, and costs to support independent reconciliation.

### 4.7.4 Research Limitations and Unverified Execution Assumptions

Historical prices do not establish actual order fills, borrowing availability, or futures funding terms. Simulated returns will be clearly distinguished from live trading performance.

## 4.8 Chapter Summary

This chapter establishes a transparent backtesting and validation framework. The course's unconstrained backtest is preserved as the starting point; normalized portfolio accounting is a separate comparison tool. Transaction costs, signal timing, portfolio exposures, and final-test protection are explicitly documented. Chapter 5 defines how the resulting performance will be interpreted.
