# Chapter 3 — Strategy Research, Signal Development, and Portfolio Construction

**Research status:** Strategy design and methodological specification. Empirical findings will be added after implementation and validation.

## 3.1 Introduction

Statistical arbitrage is a systematic investment approach that seeks to identify potentially predictable relationships in financial market data and translate those relationships into trading decisions. Unlike traditional arbitrage, statistical arbitrage does not generally rely on guaranteed price convergence. Instead, it uses probabilistic relationships that may or may not persist under changing market conditions.

This research investigates momentum and mean-reversion strategies in cryptocurrency markets and examines whether combining these approaches into a blended portfolio can improve risk-adjusted performance.

The research considers three principal strategy configurations:

1. Momentum-based trading.
2. Mean-reversion-based trading.
3. A blended portfolio combining momentum and mean-reversion strategies.

Each strategy will be developed using historical market information, economically motivated hypotheses, and predefined trading rules. The resulting signals will be evaluated using the backtesting framework described in Chapter 4.

The principal objective is not simply to identify strategies with positive historical returns, but to investigate whether their performance remains economically meaningful after accounting for trading costs, portfolio exposure, and changes in market conditions.

## 3.2 Momentum Strategy

### 3.2.1 Economic Rationale and Return Continuation

Momentum refers to the tendency of an asset's historical price movement to continue over a subsequent investment horizon.

The economic motivation for momentum includes gradual information diffusion, delayed investor reactions, behavioral underreaction, and persistent investment flows.

In cryptocurrency markets, changes in trading activity, market participation, and investor sentiment may contribute to temporary return continuation.

However, momentum is not expected to exist uniformly across all cryptocurrencies or investment horizons. Its effectiveness may depend on market conditions, asset liquidity, volatility, and transaction costs.

### 3.2.2 Time-Series and Cross-Sectional Momentum

Time-series momentum evaluates an asset's return history independently and uses historical performance to determine its directional trading signal.

Cross-sectional momentum compares returns across multiple assets and ranks securities according to their relative performance.

For asset $$\(i\)$$, a simple momentum signal over a lookback period $$\(L\)$$ can be represented as:

$$
\[
M_{i,t}^{(L)}=\frac{P_{i,t}}{P_{i,t-L}}-1
\]
$$
where $$\(P_{i,t}\)$$ represents the asset price at time $$\(t\)$$.

A positive signal may indicate an opportunity to establish long exposure, while a negative signal may indicate short exposure or an alternative defensive position, subject to the instrument and portfolio construction rules.

This formulation provides an initial research baseline. More sophisticated signals will be considered only where economically justified.

### 3.2.3 Investment Horizons and Holding Periods

The Wall Street Quants course identifies investment horizon as an important dimension of momentum research, suggesting that longer horizons may be more favorable for return continuation.

The research will investigate whether momentum signals differ across selected lookback and holding periods.

The precise horizons will be selected using the development sample and documented before final out-of-sample testing.

The analysis will distinguish the historical window used to construct a signal from the period over which the resulting position is held.

### 3.2.4 Trading Activity and New Information

Momentum may become more pronounced during periods of increased market activity or when new information is incorporated gradually into prices.

Trading volume and changes in trading activity will be considered as potential conditioning variables.

A volume-based activity measure may be defined as:

\[
A_{i,t}=\frac{V_{i,t}}{\overline{V}_{i,t,L}}
\]

where \(V_{i,t}\) represents observed trading volume and the denominator represents average volume over a historical lookback window.

This measure can help investigate whether momentum differs between relatively active and inactive market periods.

Trading volume is only a proxy for market activity; it does not directly identify the arrival of economically meaningful information.

### 3.2.5 Seasonality and Cryptocurrency Trading Patterns

Cryptocurrency markets generally trade continuously, creating opportunities to examine calendar and trading-session effects.

The research may investigate differences between weekday and weekend behavior and, where appropriate, intraday trading periods.

Potential explanations include changes in institutional participation, liquidity, and trading activity.

Daily price data can support weekday and weekend analysis, but intraday trading-session hypotheses require sufficiently granular observations.

### 3.2.6 Investment Themes and Cryptocurrency Groups

Cryptocurrencies can be grouped according to observable characteristics such as market capitalization, liquidity, or economic function.

The research may investigate whether assets within a common investment theme exhibit related momentum patterns.

Any grouping method must be defined using information available at the time of portfolio formation to avoid introducing hindsight bias.

### 3.2.7 Technical and Mechanical Trading Patterns

Mechanical trading flows, including systematic rebalancing and institutional execution schedules, may contribute to temporary return predictability.

The course identifies these effects as potential research opportunities.

However, the existence of such flows cannot be inferred from price movements alone. Any hypothesis involving institutional execution behavior would require supporting evidence.

Consequently, this research will treat mechanical-flow explanations as exploratory unless appropriate data become available.

### 3.2.8 Momentum Signal Generation and Position Construction

Momentum signals will be translated into trading positions using predefined rules.

The research will distinguish between signal generation, position direction, position size, and portfolio weighting.

A simple directional signal can be expressed as:

\[
S_{i,t}^{M}=
\begin{cases}
+1 & M_{i,t}^{(L)}>0\\
-1 & M_{i,t}^{(L)}<0\\
0 & \text{otherwise}
\end{cases}
\]

This is an illustrative baseline rather than a finalized trading specification.

The implementation will determine whether short positions are permitted, whether signal thresholds are required, and how positions are allocated across assets.

### 3.2.9 Momentum Strategy Assumptions and Limitations

The momentum hypothesis assumes that historical price behavior contains information relevant to future returns.

Potential limitations include abrupt trend reversals, changing market regimes, high portfolio turnover, liquidity constraints, and execution costs.

Momentum performance may also be sensitive to lookback windows, holding periods, and portfolio construction choices.

These limitations will be evaluated empirically rather than assumed to invalidate or support the strategy.

## 3.3 Mean-Reversion and Reversal Strategy

### 3.3.1 Economic Rationale and Return Reversal

Mean reversion refers to the tendency of asset returns or relative prices to reverse following temporary deviations.

Potential economic explanations include liquidity-driven trading, short-term overreaction, temporary price pressure, and the subsequent adjustment of market prices.

Unlike momentum, reversal strategies generally anticipate that recent price movements will partially reverse rather than continue.

However, a large price movement does not necessarily represent a temporary dislocation. It may reflect permanent information or a structural change in market valuation.

### 3.3.2 Short-Term Reversal and Investment Horizons

The course suggests that shorter investment horizons may be more favorable for reversal.

A simple reversal signal can be defined as the negative of a historical return:

\[
R_{i,t}^{(L)}=-\left(\frac{P_{i,t}}{P_{i,t-L}}-1\right)
\]

Under this approach, recent positive returns generate negative reversal signals, while recent negative returns generate positive reversal signals.

The research will examine whether this relationship is present across selected cryptocurrencies and investment horizons.

The analysis will distinguish statistically observable reversal from economically tradable opportunities.

### 3.3.3 Uninformed Trading and Liquidity-Driven Price Movements

Uninformed trading refers to transactions motivated primarily by liquidity requirements rather than new information about fundamental value.

Such trading may create temporary price pressure that subsequently reverses.

The course suggests investigating reversal under conditions of relatively limited information activity.

Historical trading volume and price movements may provide partial indicators of trading conditions, but they cannot reliably distinguish informed from uninformed investors on their own.

The research will therefore avoid interpreting volume-based signals as direct measures of investor information.

### 3.3.4 Liquidation Events and Temporary Market Dislocations

Cryptocurrency markets may experience forced liquidations and abrupt changes in market liquidity.

These events can produce large price movements and potential subsequent reversals.

The course identifies liquidation-related market dislocations as a possible reversal research direction.

Testing this mechanism directly would require suitable liquidation, derivatives, or market microstructure data.

Where these data are unavailable, the research may examine observable volatility and return dislocations without claiming that they were caused by forced liquidations.

### 3.3.5 Relative-Value Trading — Correlated Pairs and Baskets

Relative-value strategies investigate relationships between two or more assets.

Pairs trading is a common example in which a trader identifies deviations from an estimated relationship between two securities and establishes offsetting positions in anticipation of convergence.

For two assets, a simple spread representation is:

\[
Z_t=P_{A,t}-\beta P_{B,t}
\]

where \(\beta\) represents an estimated hedge ratio.

If the spread exhibits sufficiently stable mean-reverting behavior, deviations from its historical equilibrium may be used to generate trading signals.

However, correlation alone does not establish a stable long-run equilibrium relationship.

Cointegration testing, hedge-ratio stability, and structural-break analysis may be necessary depending on the selected pairs-trading method.

Pairs trading is considered a potential extension of the mean-reversion research rather than a required independent strategy.

### 3.3.6 Macroeconomic Conditions, Volatility, and Return Dispersion

The course suggests investigating whether reversal becomes more pronounced during periods of heightened volatility or macroeconomic dislocation.

Possible conditioning variables include realized volatility, return dispersion, and pairwise correlations.

For a return series, realized volatility over a historical window may be estimated using:

\[
\sigma_{i,t}^{(L)}
=\sqrt{\frac{1}{L-1}
\sum_{k=0}^{L-1}(r_{i,t-k}-\bar r_{i,t})^2}
\]

The research may compare reversal behavior across high- and low-volatility environments.

These regimes must be identified using information available at the relevant trading decision time.

### 3.3.7 Mean-Reversion Signal Generation and Position Construction

Mean-reversion signals will be constructed using historical return deviations or appropriately specified relative-value measures.

One potential approach is a standardized deviation:

\[
Z_{i,t}=\frac{X_{i,t}-\mu_{i,t}}{\sigma_{i,t}}
\]

where \(X_{i,t}\) is the observed variable and \(\mu_{i,t}\) and \(\sigma_{i,t}\) are historical estimates.

A reversal signal may take the opposite direction of sufficiently large deviations.

Signal thresholds, holding periods, and position sizing rules will be established using development-period evidence.

### 3.3.8 Mean-Reversion Strategy Assumptions and Limitations

Mean-reversion strategies depend on the assumption that selected deviations are temporary.

Important limitations include persistent trends, changing equilibrium relationships, structural breaks, transaction costs, and adverse market conditions.

Relative-value positions may also carry residual market exposure and financing requirements.

These risks will be explicitly considered in portfolio construction and backtesting.

## 3.4 Blended Statistical Arbitrage Strategy

### 3.4.1 Economic Motivation for Combining Strategies

Momentum and mean reversion are based on different hypotheses about return behavior.

Momentum seeks to benefit from return continuation, while mean reversion seeks to benefit from return reversal.

Combining these approaches may improve portfolio diversification when their returns are not perfectly correlated.

However, diversification benefits are not guaranteed. Both strategies may experience losses simultaneously, particularly during abrupt market changes.

### 3.4.2 Momentum and Mean-Reversion Return Relationships

The research will examine the relationship between the return series generated by the standalone strategies.

Particular attention will be given to strategy correlation, changes in correlation across market regimes, and the effect of combining different investment horizons.

The analysis will investigate whether the two strategies provide complementary exposures or largely offset each other's signals.

### 3.4.3 Strategy Correlation and Diversification

For momentum and mean-reversion strategy returns, portfolio variance can be expressed as:

\[
\sigma_P^2 =
w_M^2\sigma_M^2+
w_R^2\sigma_R^2+
2w_Mw_R\rho_{MR}\sigma_M\sigma_R
\]

where \(w_M\) and \(w_R\) are strategy allocations, \(\sigma_M\) and \(\sigma_R\) are their volatilities, and \(\rho_{MR}\) is their return correlation.

The equation demonstrates that portfolio risk depends on both individual strategy risks and their covariance.

The empirical research will determine whether the resulting diversification is economically meaningful.

### 3.4.4 Portfolio Weighting Approaches

The course recommends considering portfolio weighting when more than one compelling strategy is identified.

This research will investigate predefined weighting methods rather than selecting weights solely to maximize historical returns.

Weighting rules will be documented before final out-of-sample testing.

### 3.4.5 Equal-Weighted and Volatility-Weighted Portfolios

An equal-weighted blended portfolio provides a simple benchmark:

\[
r_{P,t}=0.5r_{M,t}+0.5r_{R,t}
\]

An alternative is inverse-volatility weighting, where lower-volatility strategies receive relatively greater allocations.

For two strategies:

\[
w_M=
\frac{1/\sigma_M}{1/\sigma_M+1/\sigma_R}
\]

\[
w_R=1-w_M
\]

Volatility estimates must use historical information available at the allocation decision time.

Neither approach guarantees superior performance.

### 3.4.6 Portfolio Exposure and Risk Considerations

Portfolio weights must be distinguished from the underlying long and short asset exposures.

Combining two strategies can change gross exposure, net exposure, market sensitivity, and transaction costs.

The research will therefore distinguish between strategy-level capital allocations and the final asset-level positions.

Dollar neutrality will not be treated as equivalent to beta neutrality.

### 3.4.7 Blended Portfolio Construction Rules

The blended portfolio will combine momentum and mean-reversion positions according to predefined allocation rules.

Where both strategies trade the same asset, their signed positions will be combined before determining the final asset-level trade.

This allows the research to evaluate whether overlapping or opposing signals reduce net exposure or trading requirements.

Portfolio construction will be evaluated consistently with the backtesting assumptions in Chapter 4.

### 3.4.8 Blended Strategy Assumptions and Limitations

The blended approach assumes that combining distinct return patterns may provide useful diversification.

Its performance may be affected by unstable correlations, changes in strategy volatility, estimation error, and transaction costs.

The research will evaluate whether any improvement persists after controlling for exposure and implementation assumptions.

## 3.5 Strategy Implementation Specifications

### 3.5.1 Investment Universe and Eligible Assets

The investment universe will consist of cryptocurrencies for which sufficiently reliable historical market data are available.

Asset eligibility will consider data completeness, historical availability, and liquidity proxies.

The final selection rules will be documented before empirical testing.

### 3.5.2 Signal Definitions and Required Inputs

The initial research will emphasize historical price and trading-volume information, consistent with the course's suggested data sources.

Additional indicators may be introduced when they address a clearly defined hypothesis and are supported by available data.

All features will be constructed using information available at the signal formation time.

### 3.5.3 Position Sizing and Rebalancing Rules

Each strategy will specify its position direction, sizing method, holding period, and rebalancing frequency.

The initial research will distinguish signal strength from portfolio allocation.

Position sizing and rebalancing decisions will be evaluated for their effects on turnover, exposure, and transaction costs.

### 3.5.4 Long and Short Position Assumptions

Short exposure will be treated as a modeling assumption unless the relevant trading instrument, borrowing arrangement, or derivatives implementation is identified.

Historical spot market prices do not establish the feasibility or cost of short positions.

### 3.5.5 Strategy Parameters and Selection Criteria

Strategy parameters will be selected using development-period information.

The research will avoid choosing parameters based on the final test period.

Selection criteria will consider return predictability, risk-adjusted performance, trading costs, stability, and economic rationale.

## 3.6 Chapter Summary

This chapter establishes the research framework for momentum, mean-reversion, and blended statistical arbitrage strategies in cryptocurrency markets.

Momentum strategies investigate return continuation, while mean-reversion strategies investigate temporary price reversals. The blended approach evaluates whether combining these patterns can improve portfolio-level performance.

The chapter defines the economic motivations, candidate signals, position-construction methods, and principal limitations of each approach.

The next chapter will describe the backtesting and validation procedures used to evaluate these strategies empirically.
