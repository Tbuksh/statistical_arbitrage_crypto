# Chapter 3 — Strategy Research, Signal Development, and Portfolio Construction

> **Research status:** Strategy design and methodological specification. Signal parameters and empirical results remain subject to development-period testing.

## 3.1 Introduction

Statistical arbitrage is a systematic investment approach that seeks to identify potentially predictable relationships in financial market data and translate them into trading decisions. Unlike traditional arbitrage, it relies on probabilistic relationships rather than guaranteed convergence. This research investigates momentum and mean-reversion strategies in cryptocurrency markets and examines whether combining them into a blended portfolio improves risk-adjusted performance.

Three configurations will be examined: standalone momentum, standalone mean reversion, and a blended portfolio. Each strategy will be specified using an economic rationale, historical information, predefined trading rules, and explicit position-construction assumptions. Their profitability will be evaluated only after applying the consistent backtesting and validation procedures in Chapter 4.

## 3.2 Momentum Strategy

### 3.2.1 Economic Rationale and Return Continuation

Momentum refers to the tendency of an asset's historical price movement to continue over a subsequent investment horizon. Possible explanations include gradual information diffusion, investor underreaction, herding, and persistent investment flows. In cryptocurrency markets, changes in investor attention and trading activity may contribute to return continuation. Momentum is not assumed to exist uniformly across assets, horizons, or market conditions.

### 3.2.2 Time-Series and Cross-Sectional Momentum

Time-series momentum evaluates an asset relative to its own historical performance. Cross-sectional momentum ranks assets relative to other assets in an eligible investment universe. For asset $i$, a simple lookback return is:

$$
M_{i,t}^{(L)} = \frac{P_{i,t}}{P_{i,t-L}} - 1
$$

where $P_{i,t}$ is the observed asset price at time $t$ and $L$ is the lookback length. Positive or negative values may inform directional positions, but the final rule must specify whether shorting is permitted, the decision threshold, and position size. Cross-sectional ranking requires an explicitly defined, point-in-time eligible universe.

### 3.2.3 Investment Horizons and Holding Periods

The course identifies investment horizon as a central momentum research dimension. The study will distinguish the lookback period used to construct a signal from the subsequent holding period. Candidate horizons will be assessed using development data, and the final set will be frozen before out-of-sample testing. Momentum may differ substantially across short, intermediate, and longer horizons.

### 3.2.4 Trading Activity and New Information

Momentum may be more pronounced during periods of elevated market activity or when information is incorporated gradually into prices. Historical volume and relative activity will be examined as potential conditioning variables. An illustrative measure is:

$$
A_{i,t} = \frac{V_{i,t}}{\overline{V}_{i,t,L}}
$$

where $V_{i,t}$ is observed trading volume and $\overline{V}_{i,t,L}$ is the average volume over a specified historical window. The measure is a proxy for activity, not direct evidence of new information or informed trading. If the signal is formed at the end of period $t$, its first eligible return is in a subsequent period.

### 3.2.5 Seasonality and Cryptocurrency Trading Patterns

Cryptocurrency spot markets generally operate continuously. The research may investigate weekday/weekend differences and, if suitable intraday data are available, trading-session effects. Daily data can support calendar-day comparisons but cannot establish intraday patterns. Any observed seasonality must be interpreted cautiously in light of multiple testing and changes in market participation.

### 3.2.6 Investment Themes and Cryptocurrency Groups

Cryptocurrencies may be grouped by contemporaneously observable attributes such as market capitalization, liquidity, or economic function. The research may investigate whether groups exhibit related momentum patterns. Group definitions must be available at portfolio formation and should not be reconstructed using future classifications.

### 3.2.7 Technical and Mechanical Trading Patterns

Mechanical execution and portfolio rebalancing flows may influence short-term returns. The course identifies such effects as potential research directions. However, price and volume alone do not establish institutional execution behavior. Claims about particular flow mechanisms will be treated as exploratory unless supported by appropriate evidence.

### 3.2.8 Momentum Signal Generation and Position Construction

A simple illustrative time-series signal is:

$$
S_{i,t}^{M} =
\begin{cases}
+1, & M_{i,t}^{(L)} > 0,\\
-1, & M_{i,t}^{(L)} < 0,\\
0, & \text{otherwise}.
\end{cases}
$$

This is a baseline definition, not a finalized trading rule. The implementation will separately specify signal thresholds, asset eligibility, long/short feasibility, weighting, rebalancing frequency, and how conflicting signals are resolved. All estimated features will use information available at the decision time.

### 3.2.9 Momentum Strategy Assumptions and Limitations

Momentum can fail during abrupt trend reversals and regime shifts. Trading costs, turnover, liquidity, crowded positioning, and parameter sensitivity may erode gross performance. Statistical predictability does not necessarily imply positive net returns. These limitations will be examined through the backtesting and evaluation framework.

## 3.3 Mean-Reversion and Reversal Strategy

### 3.3.1 Economic Rationale and Return Reversal

Reversal describes the tendency for recent returns to be followed by movements in the opposite direction. Mean reversion more specifically refers to a variable or relationship returning toward an estimated reference level. Possible mechanisms include temporary liquidity pressure, overreaction, and subsequent price correction. Not every large movement is temporary; it may instead reflect permanent repricing.

### 3.3.2 Short-Term Reversal and Investment Horizons

The course emphasizes short-horizon reversal as a research direction. A simple contrarian score based on the lookback return is:

$$
R_{i,t}^{(L)} = -\left(\frac{P_{i,t}}{P_{i,t-L}} - 1\right)
$$

A positive score follows a negative historical return and vice versa. Whether the relationship is predictive and tradable will be determined empirically. Lookback and holding horizons will be defined separately.

### 3.3.3 Uninformed Trading and Liquidity-Driven Price Movements

Liquidity-motivated transactions may produce temporary price pressure followed by reversal. The course suggests exploring reversal in settings with limited information arrival. Volume and returns can indicate market activity but cannot reliably identify informed versus uninformed traders. The research will not equate low volume with an absence of information.

### 3.3.4 Liquidation Events and Temporary Market Dislocations

Forced liquidations and abrupt liquidity changes may generate sharp cryptocurrency price movements. Direct testing of liquidation-driven reversal would require suitable liquidation or derivatives data. Without those inputs, large return or volatility dislocations may be studied descriptively, but their causes will not be asserted.

### 3.3.5 Relative-Value Trading — Correlated Pairs and Baskets

Pairs trading investigates deviations from an estimated relationship between two assets. An illustrative spread is:

$$
Z_t = P_{A,t} - \beta P_{B,t}
$$

where $\beta$ is an estimated hedge ratio. A standardized spread can be defined as:

$$
z_t = \frac{Z_t - \mu_{Z,t}}{\sigma_{Z,t}}
$$

Correlation alone does not establish a stable equilibrium or cointegration. Any pairs implementation must examine spread stability, hedge-ratio estimation, structural breaks, and the feasibility of both trading legs. Pairs trading is a potential mean-reversion extension, not a mandatory fourth standalone strategy.

### 3.3.6 Macroeconomic Conditions, Volatility, and Return Dispersion

Reversal may differ during high-volatility periods or market dislocations. A historical rolling sample standard deviation can be estimated as:

$$
\sigma_{i,t}^{(L)} =
\sqrt{\frac{1}{L-1}\sum_{k=0}^{L-1}
\left(r_{i,t-k}-\overline{r}_{i,t}^{(L)}\right)^2}
$$

where $\overline{r}_{i,t}^{(L)}$ is the mean over the same $L$ observations. High/low volatility regimes will be determined using point-in-time information, and any macroeconomic interpretation will depend on the availability of relevant data.

### 3.3.7 Mean-Reversion Signal Generation and Position Construction

For an observed variable $X_{i,t}$, a standardized deviation may be calculated as:

$$
z_{i,t} = \frac{X_{i,t}-\mu_{i,t}}{\sigma_{i,t}}
$$

Historical estimates $\mu_{i,t}$ and $\sigma_{i,t}$ must be constructed without future information. An illustrative reversal position would take the opposite direction of sufficiently large deviations. Final thresholds, holding periods, and sizing rules will be specified from development-period evidence.

### 3.3.8 Mean-Reversion Strategy Assumptions and Limitations

Mean-reversion strategies are vulnerable to persistent trends, structural breaks, unstable reference levels, and trading costs. Relative-value positions may retain market beta and incur financing costs. Reversal signals must therefore be assessed for both statistical predictability and implementable net performance.

## 3.4 Blended Statistical Arbitrage Strategy

### 3.4.1 Economic Motivation for Combining Strategies

Momentum and mean reversion express different hypotheses about future returns. A blended portfolio may benefit from diversification if their return streams are not perfectly correlated. However, the strategies may lose money simultaneously, and blending does not guarantee improved performance.

### 3.4.2 Momentum and Mean-Reversion Return Relationships

The study will examine realized strategy correlations and their stability across investment horizons and volatility regimes. It will distinguish genuinely complementary strategies from signals that simply offset each other or generate unnecessary turnover.

### 3.4.3 Strategy Correlation and Diversification

For strategy allocations $w_M$ and $w_R$, portfolio variance is:

$$
\sigma_P^2 = w_M^2\sigma_M^2 + w_R^2\sigma_R^2
+ 2w_Mw_R\rho_{MR}\sigma_M\sigma_R
$$

where $\rho_{MR}$ is the correlation between the momentum and reversal return streams. Lower correlation can reduce variance for given allocations, but any improvement in Sharpe ratio also depends on expected returns and costs.

### 3.4.4 Portfolio Weighting Approaches

The course suggests considering portfolio weighting when more than one compelling strategy is found. This study will use transparent baseline allocations and may compare risk-aware alternatives. Weight selection will occur using development data rather than the locked final-test sample.

### 3.4.5 Equal-Weighted and Volatility-Weighted Portfolios

An equal-weighted *strategy-return* blend can be represented as:

$$
r_{P,t}^{\mathrm{gross}} = 0.5r_{M,t}^{\mathrm{gross}} + 0.5r_{R,t}^{\mathrm{gross}}
$$

This identity is a simplified return-stream comparison; an executable combined portfolio must recompute underlying asset holdings, netted trades, and transaction costs. For inverse-volatility weighting:

$$
w_{M,t} = \frac{1/\widehat{\sigma}_{M,t}}{1/\widehat{\sigma}_{M,t}+1/\widehat{\sigma}_{R,t}}
$$

$$
w_{R,t}=1-w_{M,t}
$$

Volatility estimates must be based on past data. Neither weighting scheme guarantees superior net risk-adjusted returns.

### 3.4.6 Portfolio Exposure and Risk Considerations

Strategy allocations differ from the final asset-level long and short exposures. The blend may change gross exposure, net exposure, benchmark beta, financing needs, and turnover. Dollar neutrality does not imply beta neutrality. Comparisons will distinguish unconstrained and normalized frameworks.

### 3.4.7 Blended Portfolio Construction Rules

Where strategies hold the same cryptocurrency, signed target holdings will be combined before calculating the final asset-level trade. This approach captures offsetting positions and allows transaction costs to be assessed on the net executed change rather than double-counting theoretical strategy trades. Allocation and netting rules will be documented before final testing.

### 3.4.8 Blended Strategy Assumptions and Limitations

Diversification depends on changing covariances, individual strategy quality, and implementation costs. A poorly performing strategy can reduce blended returns even if volatility falls. The central hypothesis is that the blend improves **net risk-adjusted performance**, not merely that it produces a smoother gross equity curve.

## 3.5 Strategy Implementation Specifications

### 3.5.1 Investment Universe and Eligible Assets

The universe will consist of cryptocurrencies with sufficiently reliable point-in-time historical data. Eligibility will consider listing dates, observation completeness, and liquidity proxies. The design will seek to mitigate survivorship and selection bias.

### 3.5.2 Signal Definitions and Required Inputs

Initial signals will prioritize historical price and trading-volume information consistent with the course. Additional variables require a clearly articulated hypothesis and data provenance. Every signal must be timestamped so that the earliest permissible trade can be established.

### 3.5.3 Position Sizing and Rebalancing Rules

Signal direction, size, holding period, and rebalancing frequency will be defined independently. Turnover and trading costs will be calculated from changes in actual target holdings, not from signal counts alone.

### 3.5.4 Long and Short Position Assumptions

Short positions will remain hypothetical unless an implementable instrument and financing convention are identified. Spot price histories do not establish borrow availability or derivatives funding costs.

### 3.5.5 Strategy Parameters and Selection Criteria

Parameters will be selected from development-period evidence using economic rationale, stability, risk-adjusted performance, and implementation cost considerations. Final-test data will not be used for parameter selection.

## 3.6 Chapter Summary

This chapter defines the proposed momentum, mean-reversion, and blended strategies, their economic motivations, candidate signals, and portfolio-construction principles. Chapter 4 specifies how their historical performance will be simulated and validated. No claim of profitability is made before empirical testing.
