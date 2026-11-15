# Chapter 2 — Research Methodology

## 2.1 Introduction

This research adopts a systematic, empirical, and hypothesis-driven methodology to investigate momentum, mean-reversion, and blended statistical arbitrage strategies in cryptocurrency markets.

The methodology follows a seven-step quantitative research process, beginning with defining the research problem and hypotheses and concluding with the evaluation and interpretation of empirical findings.

The primary objective is to investigate potential return predictability in cryptocurrency markets, translate statistical signals into systematic trading strategies, and determine whether combining momentum and mean-reversion strategies improves portfolio-level risk-adjusted performance.

The research framework emphasizes economic justification, historical data quality, transparent signal construction, realistic trading assumptions, and robust out-of-sample validation.

The following sections describe the seven stages of the research process.

## 2.2 Seven-Step Research Methodology

### 2.2.1 Step 1: Understand — Research Problem and Strategy Definition

The first step establishes the research problem, economic motivation, research hypotheses, and proposed investment strategies.

The research investigates two potentially distinct sources of return predictability in cryptocurrency markets: momentum and mean reversion.

Momentum strategies seek to identify return continuation, while mean-reversion strategies investigate whether recent price movements or deviations from statistical relationships subsequently reverse.

The research also proposes a blended portfolio that combines these approaches to investigate potential diversification benefits and improvements in risk-adjusted performance.

At this stage, the research framework defines the investment universe, candidate trading signals, investment horizons, portfolio objectives, and evaluation criteria.

The research hypotheses and questions developed in Chapter 1 provide the foundation for the subsequent empirical investigation.

**Expected output:** A clearly defined research problem, testable hypotheses, research questions, and initial strategy specifications.

### 2.2.2 Step 2: Collect — Historical Cryptocurrency Market Data

The second step involves collecting historical cryptocurrency market data required to investigate the proposed strategies.

The primary dataset will include historical prices and trading volumes for selected cryptocurrencies.

Where relevant and available, additional variables may include market capitalization, trading activity, volatility indicators, and broader market conditions.

The research will document the data sources, observation frequency, historical sample periods, asset-selection criteria, and data availability.

Particular attention will be given to the reliability and consistency of observations across cryptocurrencies and trading periods.

The data collection process will also consider asset listing dates, exchange differences, missing observations, and potential survivorship bias.

Assets will be evaluated according to their historical availability rather than assuming that every cryptocurrency was eligible for trading throughout the entire research period.

**Expected output:** A documented historical dataset with identified data sources, sample coverage, asset eligibility, and known data-quality limitations.

### 2.2.3 Step 3: Explore and Visualize — Exploratory Data Analysis

The third step involves exploratory data analysis (EDA) to understand the statistical characteristics of cryptocurrency market data.

The analysis will examine historical price behavior, return distributions, volatility, trading volumes, and relationships between selected cryptocurrencies.

Descriptive statistics and visualizations will be used to identify patterns, anomalies, and potential statistical relationships relevant to the momentum and mean-reversion hypotheses.

The exploratory analysis may include return distributions, rolling volatility, autocorrelation, cross-asset correlations, and differences across investment horizons.

Where appropriate, the research will also investigate changes in statistical relationships across market conditions.

The purpose of EDA is to understand the data, identify potential limitations, and inform subsequent strategy development rather than establish trading profitability.

Exploratory findings used for model selection will be restricted to the development period to preserve the independence of the final out-of-sample evaluation.

**Expected output:** Descriptive statistics, exploratory visualizations, initial statistical observations, and a documented assessment of data characteristics.

### 2.2.4 Step 4: Clean and Transform — Data Preparation and Feature Engineering

The fourth step prepares the historical dataset for statistical modeling and systematic strategy development.

Data preparation will include identifying missing or duplicate observations, aligning timestamps, examining unusual values, and applying consistent return calculations.

The research will distinguish missing observations from periods when an asset was not yet listed or otherwise eligible for trading.

Relevant market variables will be transformed into features suitable for investigating momentum and mean-reversion behavior.

Potential features include lagged returns, rolling volatility, trading-volume measures, moving averages, standardized deviations, and relative-price relationships.

All features will be constructed using information available at the relevant decision time to minimize look-ahead bias and data leakage.

The research will use chronological data partitioning to distinguish strategy development and validation from final out-of-sample evaluation.

The final-test period, January 2025 through October 2026, will remain excluded from exploratory model selection, parameter tuning, and strategy optimization.

**Expected output:** A cleaned, time-aligned, and validated research dataset with reproducible features and clearly defined chronological sample partitions.

### 2.2.5 Step 5: Develop — Statistical Arbitrage Strategies and Portfolio Construction

The fifth step develops systematic trading strategies based on the research hypotheses.

Three principal approaches will be investigated.

**Momentum Strategy**

The momentum strategy will use historical return information and selected market characteristics to investigate potential return continuation.

Candidate signals may include time-series momentum, cross-sectional momentum, and indicators of trading activity.

The strategy will specify signal formation, position direction, investment horizons, holding periods, and portfolio allocation rules.

**Mean-Reversion Strategy**

The mean-reversion strategy will investigate whether recent cryptocurrency returns or deviations from selected statistical relationships subsequently reverse.

Potential approaches include short-term return reversal, standardized price deviations, and relative-value relationships.

Pairs trading may be considered as an extension where suitable statistical relationships and sufficient historical data are available.

**Blended Strategy**

The blended strategy will combine momentum and mean-reversion approaches within a common portfolio-construction framework.

Potential weighting methods include equal allocation, volatility-based weighting, and other risk-aware approaches.

The research will investigate whether combining strategies with different return characteristics provides diversification benefits or improves risk-adjusted performance.

The exact trading rules, signal parameters, portfolio weights, and position-sizing assumptions will be documented in Chapter 3.

Strategy selection and parameter calibration will use development-period information rather than final out-of-sample observations.

**Expected output:** Clearly specified momentum, mean-reversion, and blended strategies with reproducible signal definitions, position-construction rules, and portfolio weighting methods.

### 2.2.6 Step 6: Validate — Backtesting and Strategy Validation

The sixth step evaluates the proposed strategies using historical backtesting and out-of-sample validation.

Momentum, mean-reversion, and blended strategies will be assessed under consistent assumptions regarding execution timing, transaction costs, portfolio accounting, and exposure.

The initial backtesting approach will follow the unconstrained framework introduced in the Wall Street Quants course.

A separate normalized portfolio framework will support controlled comparisons between strategies.

The research will distinguish gross returns from net returns after estimated transaction costs.

The course's market-order cost assumption of 7 basis points in commissions and 13 basis points in slippage, totaling 20 basis points per executed traded notional, will provide the initial execution-cost baseline.

The backtesting framework will also consider portfolio turnover, long and short positions, gross and net exposure, financing assumptions, and drawdowns.

Before empirical strategy evaluation, portfolio-accounting calculations will be checked using synthetic test cases.

Strategy development and parameter selection will remain separate from the final out-of-sample evaluation to reduce overfitting and data-snooping risk.

Where feasible, robustness checks will examine alternative investment horizons, volatility regimes, transaction-cost assumptions, and portfolio weighting methods.

The detailed backtesting framework, accounting conventions, and validation procedures are presented in Chapter 4.

**Expected output:** Validated historical backtests, portfolio-accounting records, gross and net strategy returns, and documented robustness results.

### 2.2.7 Step 7: Communicate and Visualize — Performance Evaluation and Research Findings

The final step involves presenting, comparing, and interpreting the empirical findings.

The research will evaluate momentum, mean-reversion, and blended strategies using consistent performance measures.

The principal evaluation metrics will include total and annualized returns, volatility, Sharpe ratios, maximum drawdowns, and alpha and beta relative to a specified cryptocurrency benchmark.

Additional measures will include portfolio turnover, transaction costs, gross and net exposure, and correlations between strategy returns.

Results will be communicated through summary tables, cumulative return charts, drawdown analysis, risk-adjusted performance comparisons, and supporting statistical evidence.

The analysis will distinguish statistical return predictability from economically meaningful trading performance.

Particular attention will be given to whether the blended portfolio improves net risk-adjusted performance relative to the standalone strategies and whether any observed improvement remains robust across market conditions.

The final discussion will evaluate the research hypotheses and answer the research questions introduced in Chapter 1.

The analysis will also identify methodological limitations, implications for quantitative portfolio management, and opportunities for future research.

The detailed performance evaluation framework and empirical findings are presented in Chapter 5.

**Expected output:** Comparative performance tables, visualizations, hypothesis evaluations, research-question responses, and evidence-based conclusions.

## 2.3 Research Framework and Chapter Alignment

The seven-step methodology provides a consistent framework linking the research hypotheses to the empirical analysis.

| Research Step | Primary Activity | Research Documentation |
|---|---|---|
| Step 1 — Understand | Define hypotheses, objectives, and strategy concepts | Chapters 1–2 |
| Step 2 — Collect | Acquire and document historical cryptocurrency data | Chapter 2 |
| Step 3 — Explore and Visualize | Examine statistical characteristics and relationships | Chapter 2 |
| Step 4 — Clean and Transform | Prepare data and construct research features | Chapter 2 |
| Step 5 — Develop | Construct momentum, reversal, and blended strategies | Chapter 3 |
| Step 6 — Validate | Backtest strategies and assess robustness | Chapter 4 |
| Step 7 — Communicate and Visualize | Evaluate performance and interpret findings | Chapter 5 |

Each research step will be supported by corresponding Jupyter notebooks, code, configurations, and documentation maintained in the project repository.

This organization is intended to make the research process transparent, reproducible, and suitable for independent review.

## 2.4 Chapter Summary

This chapter establishes the seven-step empirical research methodology used to investigate momentum, mean-reversion, and blended statistical arbitrage strategies in cryptocurrency markets.

The methodology begins with defining the research problem and hypotheses, followed by collecting and preparing historical market data, exploring statistical relationships, developing systematic trading strategies, and evaluating their performance.

The framework emphasizes chronological validation, consistent portfolio accounting, transaction-cost assumptions, and reproducibility.

Chapter 3 develops the strategy specifications and portfolio-construction methods. Chapter 4 presents the backtesting and validation framework, while Chapter 5 evaluates the empirical findings and their implications for the research hypotheses.


