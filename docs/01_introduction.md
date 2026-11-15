# Chapter 1 — Introduction and Research Framework


## Abstract

Statistical arbitrage is a class of quantitative trading strategies that uses statistical models, historical market data, and potentially predictable relationships in financial markets to identify investment opportunities. These strategies seek to exploit market inefficiencies and generate potentially positive risk-adjusted returns, although their profitability depends on the persistence of trading signals, market conditions, transaction costs, and portfolio risk management.

This research investigates statistical arbitrage strategies in cryptocurrency markets, focusing on momentum, reversal (mean reversion), and a blended approach to portfolio construction. Momentum strategies seek to capture the continuation of historical price trends, while mean-reversion strategies seek to identify temporary price movements or deviations from estimated relationships that may subsequently reverse.

The study will develop and evaluate momentum and mean-reversion strategies independently before investigating whether combining them into a blended portfolio can improve risk-adjusted performance relative to either standalone strategy. The empirical analysis will consider return predictability, portfolio diversification, strategy correlations, transaction costs, and performance across different market conditions.

The primary objective is to determine whether these statistical trading patterns provide economically meaningful opportunities in cryptocurrency markets and whether a blended strategy offers measurable diversification and risk-adjusted performance benefits. The findings will be evaluated using historical backtesting, out-of-sample analysis, and established portfolio performance measures.

## 1.1 Introduction to Statistical Arbitrage

Statistical arbitrage, commonly referred to as stat arb, is a class of quantitative investment strategies that uses statistical models, historical market data, and relationships between financial variables to identify potentially predictable patterns in asset prices, trading volumes, and returns. These strategies seek to exploit temporary market inefficiencies and statistical relationships that may provide opportunities to generate potentially positive risk-adjusted returns.

Unlike traditional arbitrage, which seeks to exploit price discrepancies between economically equivalent assets, statistical arbitrage relies on probabilistic relationships rather than guaranteed price convergence. Consequently, its profitability is uncertain and depends on the persistence of statistical signals, market conditions, transaction costs, execution quality, and portfolio risk management.

Statistical arbitrage has become an established approach within systematic investment management, particularly among quantitative hedge funds and buy-side investment firms. Strategies may focus on individual asset returns, relative-price relationships between securities, or statistical patterns observed across portfolios of financial assets. These approaches commonly employ systematic signal generation, portfolio construction, and historical backtesting to evaluate investment opportunities.

Cryptocurrency markets provide an interesting environment for statistical arbitrage research because of their continuous trading, evolving market structure, high volatility, and differences in liquidity and trading activity across assets. These characteristics may create opportunities for return predictability, although such opportunities must be supported by empirical evidence rather than assumed.

Two important return patterns examined in statistical arbitrage research are momentum and reversal (mean reversion). Momentum refers to the tendency of past price movements or returns to persist over a subsequent investment horizon. Reversal refers to the tendency of recent price movements, or deviations from an estimated equilibrium relationship, to reverse over a subsequent period.

These patterns are not necessarily mutually exclusive. Their presence and strength may differ across assets, investment horizons, market conditions, and trading environments. For example, an asset may exhibit short-term reversal following a temporary price dislocation while also displaying momentum over a longer investment horizon.

This research investigates momentum and mean-reversion strategies in cryptocurrency markets, first evaluating their individual return predictability and trading performance. It then examines whether combining the strategies into a blended portfolio can improve risk-adjusted returns through diversification and differences in strategy behavior.

The central research question is whether momentum and mean-reversion strategies provide economically meaningful trading opportunities in cryptocurrency markets and whether a blended approach delivers superior risk-adjusted performance after accounting for transaction costs and portfolio risk.

## 1.2 Historical Development of Statistical Arbitrage

The theoretical foundations of statistical arbitrage are closely related to developments in modern portfolio theory, asset pricing, market efficiency, and financial econometrics. Although statistical arbitrage emerged as a systematic trading practice during the 1980s, earlier academic research provided important frameworks for understanding financial returns, portfolio risk, diversification, and the possibility of predictable market behavior.

Markowitz (1952) introduced modern portfolio theory, establishing a framework for portfolio selection based on expected returns, risk, and diversification. His work demonstrated that portfolio risk depends not only on the risk of individual assets but also on the relationships between their returns.

Sharpe (1964) subsequently developed the Capital Asset Pricing Model (CAPM), which provided a framework for understanding the relationship between systematic market risk and expected asset returns. This development contributed to the distinction between returns associated with market risk and returns potentially attributable to other sources.

Fama (1970) formalized the Efficient Market Hypothesis (EMH), examining the extent to which financial asset prices reflect available information. Under the assumptions of market efficiency, consistently generating abnormal risk-adjusted returns using publicly available information is difficult.

These developments provided an important theoretical foundation for quantitative investment research. Statistical arbitrage investigates whether predictable return patterns or temporary market inefficiencies can exist despite market competition and whether such patterns can be exploited economically after accounting for trading costs and risk.

### 1.2.1 Emergence and Evolution of Statistical Arbitrage

**The 1980s: Emergence of Systematic Statistical Trading**

Statistical arbitrage developed into a systematic trading approach during the 1980s, including quantitative equity trading research associated with Morgan Stanley. Early computerized approaches sought to identify trading opportunities from historical relationships between securities.

One influential approach was pairs trading, which involved identifying securities whose historical prices tended to move together. When their relative-price relationship deviated from its historical behavior, a trader could establish offsetting long and short positions in anticipation of subsequent convergence.

Unlike traditional arbitrage, these strategies did not guarantee convergence or profitability. Their success depended on the stability of the underlying statistical relationships, trading execution, and market conditions.

**The 1990s and 2000s: Expansion of Quantitative Strategies**

During the 1990s and 2000s, statistical arbitrage expanded beyond simple pairs trading into broader systematic investment approaches.

Advances in computing, financial econometrics, and electronic trading enabled quantitative researchers to analyze larger investment universes, identify multiple statistical signals, and construct portfolios using systematic trading rules.

Common approaches included:

- **Pairs and basket trading:** Identifying temporary price deviations between related securities or groups of assets.
- **Cross-sectional mean reversion:** Identifying securities whose recent returns may reverse relative to their peers.
- **Factor-based statistical arbitrage:** Investigating residual return patterns after controlling for common systematic risk factors.
- **Momentum strategies:** Investigating the persistence of historical asset returns over specified investment horizons.

The development of multifactor asset-pricing models, including Fama and French (1993), also provided researchers with additional tools for understanding systematic risk exposures and evaluating investment performance.

As systematic trading became more widely adopted, transaction costs, portfolio turnover, liquidity constraints, and competition became increasingly important considerations when evaluating whether statistically predictable patterns could generate economically meaningful returns.

**The 2010s Onward: Modern Quantitative Research**

From the 2010s onward, advances in computational power, data availability, and machine-learning methods expanded the range of techniques available to quantitative investment researchers.

Modern statistical arbitrage research may incorporate multidimensional statistical models, machine-learning methods, dynamic portfolio construction, volatility and liquidity modeling, and market-regime analysis.

These methods can help researchers investigate complex relationships between financial variables, improve signal estimation, and evaluate interactions between multiple trading strategies.

However, greater model complexity does not eliminate the need for economically justified research hypotheses, robust out-of-sample validation, or realistic trading assumptions.

In particular, models developed using historical financial data remain exposed to overfitting, changing market relationships, transaction costs, and unexpected market conditions.

**Relevance to Cryptocurrency Markets**

The historical development of statistical arbitrage provides the foundation for investigating systematic trading strategies in cryptocurrency markets.

Cryptocurrency markets differ from traditional equity markets in their trading hours, market structure, liquidity characteristics, and volatility. Consequently, statistical patterns identified in traditional financial markets cannot automatically be assumed to apply to cryptocurrencies.

This research builds on established statistical arbitrage concepts by investigating momentum and mean-reversion strategies in cryptocurrency markets and evaluating whether combining these strategies into a blended portfolio can improve risk-adjusted performance.

### 1.2.2 Types of Statistical Arbitrage Strategies

Statistical arbitrage encompasses a range of systematic investment strategies that use statistical models, historical market data, and relationships between financial variables to identify potential trading opportunities.

These strategies differ in their economic rationale, assumptions about return predictability, investment horizons, signal-generation techniques, and portfolio construction methods.

Broader quantitative trading approaches include momentum, mean reversion, pairs trading, and factor-based statistical arbitrage. Although these approaches share a systematic research framework, they rely on different assumptions about financial market behavior.

The following table compares these strategies across their key characteristics.

**Table 1.1: Comparison of Quantitative Trading Strategies**

| Dimension | Momentum | Mean Reversion | Pairs Trading | Factor-Based Stat Arb |
|---|---|---|---|---|
| Definition | Exploits return continuation | Exploits return reversal | Exploits relative-price deviations | Exploits return patterns after accounting for common factors |
| Intuition | Winners may continue winning | Extreme moves may reverse | Related assets may converge | Residual returns may contain predictable patterns |
| Economic rationale | Information diffusion, underreaction, trend-following behavior | Temporary price pressure, liquidity-driven trading, overreaction | Temporary divergence from a stable relationship | Mispricing or incomplete adjustment after factor exposures |
| Market conditions | Potentially stronger during persistent trends | Potentially stronger following temporary dislocations | Requires sufficiently stable asset relationships | Depends on factor stability and residual predictability |
| Key assumption | Historical trends retain predictive information | Deviations tend to reverse | Relative-price relationship remains stable | Factor model adequately captures systematic exposures |
| Common techniques | Lagged returns, moving averages, ranking | Z-scores, autocorrelation, contrarian signals | Spread modeling, cointegration, hedge ratios | Factor regression, residual modeling |
| Signal generation | Positive or negative historical returns | Extreme returns or deviations from reference levels | Spread deviation from estimated equilibrium | Unexpected returns after factor adjustment |
| Potential outcome | Positive returns from trend continuation | Positive returns from price corrections | Returns from spread convergence | Returns from residual predictability |
| Main limitations | Trend reversals, momentum crashes, turnover | Persistent trends, changing reference levels | Structural breaks, unstable hedge ratios | Model misspecification, changing factor exposures |
| Research use | Standalone strategy | Standalone strategy | Possible extension of reversal | Possible future extension |

The primary focus of this research is the empirical evaluation of momentum and mean-reversion strategies in cryptocurrency markets, followed by an investigation of whether combining these approaches into a blended portfolio can improve risk-adjusted performance.

Pairs trading and factor-based statistical arbitrage are included for conceptual comparison and may provide opportunities for future research.

### 1.2.3 Momentum Strategy

Momentum is a systematic investment strategy based on the tendency of assets that have performed well over a specified historical period to continue performing well over a subsequent period, while assets with weaker historical performance may continue to underperform. This phenomenon is commonly referred to as return continuation.

Momentum is an empirical relationship rather than a guaranteed property of financial markets. Its existence, strength, and economic profitability depend on the assets examined, investment horizon, market conditions, and trading costs.

**Economic Rationale**

Several explanations have been proposed for the existence of momentum in financial markets.

Investor underreaction occurs when market participants incorporate new information into asset prices gradually rather than immediately. This delayed adjustment may allow price trends to persist over subsequent trading periods.

Investor herding and return-chasing behavior may also reinforce existing trends as market participants respond to recent performance. Such behavior can temporarily strengthen momentum, although excessive price movements may eventually be followed by reversals.

Market frictions, including limited liquidity, information asymmetry, and trading constraints, can further influence the speed at which information is reflected in prices.

Momentum may also be associated with changing risk exposures rather than market inefficiency alone. Consequently, identifying historical return continuation does not establish its underlying economic cause.

**Types of Momentum**

Two common approaches to measuring momentum are time-series momentum and cross-sectional momentum.

Time-series momentum examines an asset's historical returns relative to its own previous performance. For example, a cryptocurrency with positive returns over a selected lookback period may be classified as having positive momentum.

Cross-sectional momentum compares the historical performance of multiple assets within an investment universe. Assets are ranked according to past returns, with stronger-performing assets potentially receiving higher portfolio allocations or long positions.

The distinction is important because time-series momentum evaluates the direction of an individual asset's historical performance, while cross-sectional momentum evaluates its relative performance against other assets.

**Investment Horizons**

Momentum depends on the time horizon used to measure historical returns and evaluate subsequent performance.

Short-term horizons may capture recent market activity, but they can also exhibit return reversal, particularly following temporary liquidity imbalances or excessive price movements.

Intermediate and longer investment horizons may exhibit more persistent trends, although these relationships can weaken or reverse as market conditions change.

Therefore, momentum should not be assumed to exist uniformly across all investment horizons.

**Momentum in Cryptocurrency Markets**

Cryptocurrency markets provide an interesting setting for momentum research because they operate continuously and exhibit substantial variation in volatility, liquidity, investor participation, and trading activity.

Liu and Tsyvinski (2021) provide empirical evidence of time-series momentum and investor-attention-related return predictability in cryptocurrency markets.

This suggests that historical returns and market activity may contain information relevant to future cryptocurrency returns. However, the findings do not establish that every cryptocurrency, investment horizon, or momentum strategy will generate profitable trading opportunities.

**Potential Sources of Momentum Signals**

The Wall Street Quants project guidelines identify five areas for investigating momentum:

**Investment horizon:** Examine whether return continuation exists over different historical lookback and holding periods.

**New information and trading activity:** Investigate whether elevated trading volume or investor attention strengthens momentum.

**Seasonality:** Examine whether return continuation differs across weekdays, weekends, or other recurring trading periods.

**Investment themes:** Investigate whether cryptocurrencies sharing similar market characteristics or investment themes exhibit related momentum behavior.

**Technical trading activity:** Examine whether recurring trading schedules, portfolio rebalancing, or other systematic market activity contributes to predictable price movements.

These areas provide possible research directions rather than established sources of profitability.

**Limitations**

Momentum strategies are exposed to several risks, including sudden trend reversals, momentum crashes, changing volatility, transaction costs, and excessive portfolio turnover.

A strategy may exhibit statistically significant return predictability but fail to generate positive net returns after accounting for realistic execution costs.

**Relevance to This Research**

Momentum represents the first standalone strategy examined in this study. The research will investigate whether historical cryptocurrency returns and selected market characteristics contain economically meaningful information about subsequent returns.

The resulting momentum strategy will provide one benchmark against which the mean-reversion and blended strategies can be evaluated.

### 1.2.4 Mean-Reversion (Reversal) Strategy

Mean reversion is a systematic trading approach based on the hypothesis that certain financial variables or relative-price relationships tend to return toward an estimated reference level following temporary deviations.

In return-prediction research, reversal describes the tendency for recent price movements to be followed by movements in the opposite direction.

Although the terms are closely related, they are not identical. Return reversal concerns the direction of subsequent returns, while mean reversion generally refers to the behavior of a variable around a reference level or equilibrium relationship.

A reversal strategy may therefore be based on recent returns without requiring the underlying asset price itself to be stationary.

**Economic Rationale**

Several mechanisms may contribute to return reversals.

Temporary liquidity imbalances can cause prices to move away from levels justified by prevailing market conditions. Once the immediate buying or selling pressure subsides, prices may partially reverse.

Investor overreaction may also contribute to reversal when market participants respond excessively to information or recent price movements.

Forced liquidations, market dislocations, and short-term trading pressures can create additional opportunities for temporary price deviations.

However, not every substantial price movement represents a temporary dislocation. Some movements reflect permanent changes in information, expectations, or fundamental economic conditions.

**Types of Mean-Reversion Strategies**

Mean-reversion and reversal strategies can be implemented through several approaches.

**1. Short-Term Return Reversal**

This approach investigates whether assets experiencing unusually strong recent gains subsequently underperform, while assets experiencing unusually large declines subsequently recover.

Historical returns may be used to identify potential reversal signals over selected investment horizons.

**2. Range-Based Mean Reversion**

This approach evaluates whether asset prices or other variables fluctuate around an estimated reference level, such as a moving average.

Trading signals may be generated when the variable deviates substantially from the reference level.

However, the validity of the reference level must be tested, particularly in markets experiencing persistent trends or structural changes.

**3. Pairs Trading**

Pairs trading examines the relative-price relationship between two assets.

When a historically stable relationship deviates from its estimated equilibrium, a trader may establish offsetting long and short positions in anticipation of convergence.

Potential techniques include spread analysis, hedge-ratio estimation, cointegration testing, and standardized deviation measures.

High return correlation alone does not establish that two asset prices have a stable long-run equilibrium relationship.

**4. Basket or Relative-Value Mean Reversion**

This approach extends the pairs-trading concept to groups of related assets.

Rather than examining a single pair, the strategy investigates whether an individual asset or subset of assets deviates from a broader portfolio, basket, or statistical relationship.

**Potential Sources of Reversal Signals**

The Wall Street Quants project guidelines emphasize four research areas:

**Investment horizon:** Investigate whether reversal is more pronounced over shorter holding periods.

**Uninformed or liquidity-driven trading:** Examine whether temporary trading pressure is followed by subsequent price corrections.

**Correlation and relative-value relationships:** Investigate whether deviations between related cryptocurrency assets or baskets subsequently converge.

**Macroeconomic conditions:** Examine whether heightened volatility or market dislocations affect the frequency and magnitude of reversals.

These relationships must be evaluated empirically rather than treated as universal characteristics of cryptocurrency markets.

**Limitations**

Mean-reversion strategies are particularly exposed to persistent price trends, structural breaks, unstable equilibrium relationships, and changing liquidity conditions.

An apparent price dislocation may represent a permanent repricing rather than a temporary deviation.

Frequent trading may also produce substantial transaction costs, while short positions can introduce financing, borrowing, and execution risks.

**Relevance to This Research**

Mean reversion represents the second standalone strategy examined in this study.

The research will investigate whether historical cryptocurrency price movements and selected relative-value relationships exhibit statistically and economically meaningful reversal behavior.

The resulting strategy will be evaluated independently before being considered for inclusion in a blended portfolio.

### 1.2.5 Blended Statistical Arbitrage Strategies and Portfolio Construction

A blended statistical arbitrage strategy combines multiple trading signals or investment strategies within a common portfolio-construction framework.

Rather than relying exclusively on a single return-prediction relationship, a blended approach seeks to capture potentially complementary sources of investment returns.

The primary motivation is diversification. Combining strategies with different return patterns may reduce overall portfolio volatility and improve risk-adjusted performance, provided the strategies have sufficiently distinct risk exposures and retain economically meaningful expected returns.

**Economic Rationale**

Momentum and mean reversion represent different hypotheses about the behavior of asset returns.

Momentum assumes that historical price movements may persist, while mean reversion assumes that certain recent movements or deviations may subsequently reverse.

Although these hypotheses appear contradictory, both patterns may coexist across different assets, investment horizons, and market conditions.

For example, a cryptocurrency may exhibit momentum over several weeks while experiencing short-term reversals during periods of temporary liquidity pressure.

Consequently, combining momentum and mean-reversion strategies may provide diversification benefits if their realized portfolio returns are not perfectly positively correlated.

However, momentum and mean-reversion strategies are not automatically negatively correlated, and combining them does not guarantee improved performance.

**Portfolio Diversification and Strategy Correlation**

Modern portfolio theory provides the foundation for understanding how diversification can influence portfolio risk.

Markowitz (1952) demonstrated that portfolio risk depends on the relationships between individual asset returns, rather than simply the average risk of the constituent investments.

The same principle can be extended to combinations of trading strategies.

If momentum and mean-reversion strategies produce sufficiently different return patterns, a blended portfolio may experience lower volatility than either strategy considered in isolation at comparable risk exposure.

The potential diversification benefit depends on the volatility, expected returns, and correlation of the constituent strategies.

**Portfolio Weighting Approaches**

Several approaches may be considered when constructing a blended portfolio.

**Equal Capital Weighting:** Allocates the same proportion of capital to each strategy. This provides a transparent benchmark but does not necessarily produce equal risk contributions.

**Volatility-Based Weighting:** Adjusts strategy allocations according to their estimated volatility, potentially reducing the dominance of higher-volatility strategies.

**Risk-Based Portfolio Construction:** Considers the covariance between strategy returns and their contributions to overall portfolio risk.

**Risk-Adjusted Performance Weighting:** May allocate greater exposure to strategies with stronger estimated risk-adjusted returns, subject to estimation uncertainty and portfolio constraints.

More sophisticated optimization approaches may also be considered, although they can introduce additional estimation risk and model complexity.

**Portfolio Construction Considerations**

The economic viability of a blended strategy depends on several factors:

- Correlation between momentum and mean-reversion returns

- Individual strategy volatility and expected returns

- Portfolio exposure and concentration

- Transaction costs and turnover

- Stability of strategy relationships across market conditions

- Sensitivity to portfolio weighting assumptions

A blended strategy may underperform a standalone strategy if diversification benefits are insufficient, one component generates persistent losses, or additional trading costs offset the reduction in portfolio risk.

**Relevance to This Research**

The blended portfolio represents the central extension of this research beyond the standalone momentum and mean-reversion strategies.

The study will first evaluate both strategies independently and then investigate whether combining them improves net risk-adjusted performance.

The comparison will consider returns, volatility, Sharpe ratios, drawdowns, transaction costs, and the relationship between strategy returns.

The objective is not to assume that blending produces superior results, but to establish whether any improvement is statistically supported, economically meaningful, and robust across different market conditions.

### 1.3 Cryptocurrency Markets

Cryptocurrencies are digital assets that use cryptographic techniques and distributed ledger technologies to facilitate the recording and transfer of value. Unlike traditional financial assets, many cryptocurrencies operate on decentralized networks without relying on a single central authority to validate transactions.

Cryptocurrency markets have developed into an important area of quantitative investment research because of their distinctive trading characteristics, including continuous market operation, substantial price volatility, differences in liquidity, and evolving investor participation.

These characteristics create an environment in which historical return patterns, trading activity, and statistical relationships can be investigated using systematic quantitative methods.

### 1.3.1 Introduction and Historical Development of Cryptocurrency Markets

The development of modern cryptocurrency markets is commonly associated with the publication of Bitcoin: A Peer-to-Peer Electronic Cash System by Satoshi Nakamoto in 2008.

Bitcoin introduced a framework for transferring digital value through a peer-to-peer network using cryptographic verification and a distributed transaction ledger. The Bitcoin network began operating in January 2009.

The development of Bitcoin demonstrated the possibility of maintaining a digital asset and transaction system without relying on a conventional centralized payment intermediary.

During the following years, additional cryptocurrencies emerged with different technological designs, network objectives, and economic characteristics.

Ethereum, proposed by Vitalik Buterin in 2013 and launched in 2015, extended blockchain applications by supporting programmable smart contracts and decentralized applications.

The expansion of cryptocurrency exchanges subsequently enabled broader participation by individual investors, trading firms, market makers, and institutional investors.

As cryptocurrency markets developed, trading activity became increasingly distributed across multiple assets, exchanges, and market participants.

This development introduced additional dimensions of market behavior, including differences in liquidity, volatility, trading volume, market capitalization, and price relationships across cryptocurrencies.

The evolution of these markets also created new opportunities for empirical research into return predictability, market efficiency, momentum, reversal, and portfolio diversification.

Nevertheless, cryptocurrency markets remain exposed to substantial risks, including exchange failures, regulatory changes, market manipulation, liquidity disruptions, and structural changes in trading activity.

These characteristics make cryptocurrency markets relevant for quantitative research while requiring careful consideration of data quality, execution assumptions, and portfolio risk.

### 1.3.2 Rationale for Selecting Cryptocurrency Markets for Empirical Research

Cryptocurrency markets have been selected for this research because their market structure and trading characteristics provide an opportunity to investigate momentum, mean-reversion, and blended statistical arbitrage strategies.

Several characteristics motivate this selection.

**Continuous Trading**

Cryptocurrency spot markets generally operate twenty-four hours a day, seven days a week, unlike traditional equity markets with scheduled trading sessions.

Continuous trading allows researchers to investigate return patterns across different times of day, weekdays, weekends, and market conditions.

It also introduces challenges related to timestamp alignment, trading frequency, and the interpretation of daily return periods.

**Volatility and Price Dislocations**

Cryptocurrency prices frequently experience substantial fluctuations.

These movements may reflect changing investor expectations, market-wide developments, liquidity conditions, or trading activity.

High volatility can create opportunities for investigating momentum and reversal, although volatility alone does not establish return predictability or economic profitability.

**Differences in Liquidity and Market Capitalization**

Cryptocurrencies vary substantially in market capitalization, trading volume, and market depth.

These differences may influence the persistence of trading signals, the magnitude of temporary price movements, and the economic feasibility of implementing trading strategies.

Less-liquid assets may exhibit larger apparent opportunities while simultaneously generating higher transaction costs and execution risks.

**Market Participation and Investor Behavior**

Cryptocurrency markets include retail investors, institutional participants, proprietary trading firms, and market makers.

Differences in trading behavior, information processing, and investment horizons may contribute to variation in market activity and return patterns.

Investor attention and trading volume are therefore potentially relevant variables for investigating cryptocurrency return predictability.

**Potential Momentum and Reversal Effects**

Academic research provides motivation for examining historical return predictability in cryptocurrency markets.

Liu and Tsyvinski (2021) identify time-series momentum and investor attention as relevant predictors of cryptocurrency returns.

These findings provide a foundation for investigating whether similar patterns can be observed across the cryptocurrency universe and investment horizons considered in this research.

However, previously documented results do not guarantee that comparable relationships remain economically profitable in more recent market conditions.

**Cross-Asset Relationships and Diversification**

Cryptocurrency assets may exhibit substantial common market exposure while also differing in their individual return behavior.

These relationships create opportunities to investigate cross-sectional momentum, relative-value trading, and portfolio diversification.

They also allow researchers to evaluate whether combining trading strategies with different return characteristics improves portfolio-level risk-adjusted performance.

**Data Availability and Reproducibility**

Historical cryptocurrency price and trading-volume data are available from several exchanges and data providers.

These datasets support systematic analysis of historical returns, volatility, trading activity, and portfolio performance.

However, reliable empirical research requires careful treatment of asset listing dates, missing observations, survivorship bias, exchange-specific prices, and changes in market structure.

**Relevance to This Research**

Cryptocurrency markets provide a suitable empirical setting for investigating the existence and economic significance of momentum and mean-reversion patterns.

The research will evaluate these strategies independently before examining whether a blended portfolio can improve risk-adjusted performance.

The study will use historical market data, systematic signal construction, realistic trading-cost assumptions, and out-of-sample evaluation to assess whether the proposed strategies provide economically meaningful results.

The final conclusions will depend on empirical evidence rather than assumptions about cryptocurrency market inefficiency.

## 1.4 Research Framework and Hypotheses

This section presents the motivation, objectives, supporting literature, hypotheses, assumptions, and research questions guiding the empirical investigation of statistical arbitrage strategies in cryptocurrency markets.

The study focuses on momentum and mean-reversion strategies, followed by an evaluation of whether combining these approaches into a blended portfolio can improve risk-adjusted investment performance.

### 1.4.1 Research Motivation

Statistical arbitrage is an established approach in quantitative investment management that seeks to identify predictable patterns in financial market returns through statistical analysis and systematic trading strategies.

Momentum and mean reversion represent two important approaches to return predictability. Momentum strategies investigate whether historical return patterns persist, while mean-reversion strategies investigate whether recent price movements or deviations from estimated relationships subsequently reverse.

Although these approaches are well established in quantitative finance, their effectiveness can vary across asset classes, investment horizons, liquidity conditions, and market environments.

Cryptocurrency markets provide an interesting setting for investigating these relationships because of their continuous trading, high volatility, evolving market structure, and differences in liquidity across assets.

Existing academic research, including Liu and Tsyvinski (2021), provides evidence that historical cryptocurrency returns and investor attention can contain information relevant to future returns. However, the presence of return predictability does not necessarily establish that a trading strategy will remain profitable after transaction costs, portfolio risk, and changing market conditions are considered.

An additional motivation is the possibility that momentum and mean-reversion strategies exhibit different return characteristics across investment horizons and market conditions.

If their returns are not perfectly correlated, combining these strategies may provide portfolio diversification benefits.

This research is therefore motivated by two related objectives: identifying economically meaningful momentum and reversal patterns in cryptocurrency markets and determining whether combining these strategies improves portfolio-level risk-adjusted performance.

### 1.4.2 Research Objectives

The primary objective of this research is to investigate the empirical performance of momentum and mean-reversion statistical arbitrage strategies in cryptocurrency markets and evaluate whether combining them into a blended portfolio improves risk-adjusted returns.

The specific research objectives are:

- **Identify return predictability:** Investigate whether historical cryptocurrency prices, returns, and trading activity contain statistically meaningful momentum or reversal signals.

- **Develop standalone strategies:** Construct systematic momentum and mean-reversion strategies using clearly defined trading signals and investment rules.

- **Evaluate economic profitability:** Assess whether the standalone strategies generate economically meaningful returns after accounting for transaction costs and portfolio risk.

- **Investigate portfolio diversification:** Examine the relationship between momentum and mean-reversion strategy returns and determine whether combining them provides diversification benefits.

- **Evaluate blended portfolio performance:** Compare the net risk-adjusted performance of the blended portfolio with the standalone strategies.

- **Assess robustness:** Investigate whether strategy performance remains reasonably stable across investment horizons, market conditions, and out-of-sample observations.

The research is intended to provide an empirical comparison of the strategies rather than establish in advance that one approach is superior.

### 1.4.3 Research Literature Review

The literature supporting this research can be organized into three broad areas: modern portfolio theory and market efficiency, statistical return predictability, and cryptocurrency-specific momentum and reversal research.

**Modern Portfolio Theory and Market Efficiency**

Markowitz (1952) established the importance of diversification and the relationship between expected portfolio returns, risk, and asset-return correlations.

Sharpe (1964) introduced the Capital Asset Pricing Model, providing a framework for understanding systematic risk and expected returns.

Fama (1970) examined the Efficient Market Hypothesis, providing an important theoretical foundation for evaluating whether historical market information can systematically predict future returns.

Fama and French (1993) extended asset-pricing research by identifying common risk factors associated with stock and bond returns.

Together, these studies provide a foundation for understanding portfolio construction, systematic risk, and the evaluation of trading-strategy performance.

**Cryptocurrency Return Predictability**

Liu and Tsyvinski (2021) investigated the risks and returns of cryptocurrencies and documented evidence of time-series momentum and investor-attention-related return predictability.

Their findings motivate further investigation of historical return signals in cryptocurrency markets.

Dobrynskaya (2023), Zaremba et al. (2021), and Wen et al. (2022) are included in the research bibliography because of their relevance to cryptocurrency momentum, reversal, liquidity, and investment-horizon effects.

These studies will be critically reviewed to establish their precise methodologies, findings, limitations, and implications for the proposed strategies.

**Momentum, Reversal, and Portfolio Diversification**

Momentum and reversal research examines whether historical returns contain information about subsequent price movements.

The economic explanations considered in this literature include gradual information diffusion, investor underreaction, overreaction, temporary liquidity imbalances, and market dislocations.

Portfolio theory also suggests that combining strategies with different return characteristics may improve diversification.

However, a reduction in portfolio volatility does not necessarily imply an improvement in risk-adjusted returns.

The blended strategy therefore requires independent empirical evaluation rather than relying solely on theoretical diversification arguments.

**Research Gap**

The research seeks to contribute a consistent empirical comparison of momentum, mean reversion, and a blended portfolio within the same cryptocurrency universe, historical sample, transaction-cost framework, and performance-evaluation methodology.

This is the intended contribution of the study. Whether it represents a novel gap in the published literature will be assessed after completing the critical literature review.

### 1.4.4 Research Hypotheses and Blended Statistical Arbitrage Strategy

The study develops three primary hypotheses corresponding to the momentum strategy, mean-reversion strategy, and blended portfolio.

**Hypothesis 1 — Momentum Return Predictability**

Historical cryptocurrency returns contain information that can be used to predict subsequent returns over selected investment horizons.

H0₁: The proposed momentum signals do not demonstrate statistically meaningful return predictability.

H1₁: At least one prespecified momentum signal demonstrates statistically meaningful return predictability.

**Hypothesis 2 — Mean-Reversion Return Predictability**

Selected cryptocurrency returns or relative-price relationships exhibit reversal behavior over specified investment horizons.

H0₂: The proposed mean-reversion signals do not demonstrate statistically meaningful return predictability.

H1₂: At least one prespecified mean-reversion signal demonstrates statistically meaningful return predictability.

**Hypothesis 3 — Blended Portfolio Performance**

Combining momentum and mean-reversion strategies into a blended portfolio improves net risk-adjusted performance relative to the standalone strategies.

H0₃: The blended portfolio does not achieve a higher population net Sharpe ratio than the better-performing standalone strategy.

H1₃: The blended portfolio achieves a higher population net Sharpe ratio than both standalone strategies.

The third hypothesis represents the central portfolio-construction question of this research.

The comparison will consider net returns, volatility, Sharpe ratios, maximum drawdowns, turnover, and transaction costs.

The research will also investigate whether differences in strategy correlations and market conditions help explain the observed performance.

The methodological framework is described in Chapter 2; strategy specifications and portfolio weights are developed in Chapter 3, backtesting and validation procedures in Chapter 4, and performance evaluation in Chapter 5.

### 1.4.5 Key Assumptions and Limitations

The research relies on historical cryptocurrency market data and statistical models to investigate potential return predictability.

Several assumptions and limitations must be considered when interpreting the results.

The analysis assumes that historical observations are sufficiently reliable for systematic research, that the trading signals can be constructed using information available at the relevant decision time, and that portfolio performance can be evaluated using explicit execution and risk assumptions.

These assumptions do not imply that historical trading relationships will persist in future market conditions.

#### 1.4.5.1 Model Limitations

Statistical trading models are exposed to estimation uncertainty, overfitting, data leakage, and changes in market relationships.

A model may identify historical patterns that do not remain stable outside the development sample.

Momentum and mean-reversion signals may also exhibit different behavior across assets and investment horizons.

Portfolio construction introduces additional uncertainty because estimated expected returns, volatilities, and correlations can change over time.

The research will therefore distinguish in-sample model development from out-of-sample performance evaluation.

Historical backtesting will be used to assess the proposed strategies, but backtested returns will not be interpreted as guaranteed future investment outcomes.

#### 1.4.5.2 Literature Limitations

Academic findings are often dependent on the markets, datasets, investment horizons, and methodologies examined.

Results obtained in traditional equity markets may not transfer directly to cryptocurrency markets.

Similarly, cryptocurrency studies based on earlier market periods may not fully represent more recent trading conditions.

Differences in asset selection, liquidity assumptions, transaction costs, and performance measures can also make comparisons between published studies difficult.

The literature review will therefore distinguish established empirical findings from proposed explanations and untested assumptions.

The research will not claim a unique contribution or universal strategy profitability without supporting evidence.

#### 1.4.5.3 Economic and Macroeconomic Conditions

Cryptocurrency markets are influenced by broader financial conditions, investor risk appetite, liquidity, regulatory developments, and changes in market participation.

Periods of persistent trends may favor momentum strategies, while temporary market dislocations may create opportunities for reversal.

However, these relationships are conditional hypotheses rather than universal market rules.

Changes in volatility, correlations, and liquidity may also influence the performance of a blended portfolio.

Consequently, strategy performance will be examined across different market conditions where the available data and research design permit.

The study will also consider the effects of trading costs and execution assumptions on the economic interpretation of the results.

### 1.4.6 Research Questions

The research is organized around five questions.

**RQ1 — Momentum Predictability**

To what extent do historical cryptocurrency returns and selected market-activity variables predict subsequent returns through momentum effects across different investment horizons?

**RQ2 — Mean-Reversion Predictability**

To what extent do cryptocurrency returns or selected relative-price relationships exhibit statistically meaningful reversal behavior across different investment horizons?

**RQ3 — Standalone Strategy Profitability**

Do systematic momentum and mean-reversion strategies generate economically meaningful net returns and risk-adjusted performance after accounting for transaction costs and portfolio risk?

**RQ4 — Blended Portfolio Performance**

Does a blended portfolio combining momentum and mean-reversion strategies achieve superior net risk-adjusted performance relative to the standalone strategies?

**RQ5 — Robustness Across Market Conditions**

How do the momentum, mean-reversion, and blended strategies perform across different volatility regimes, liquidity conditions, and out-of-sample periods?

Together, these research questions establish a framework for evaluating return predictability, economic profitability, diversification, and robustness.

The subsequent chapters will define the data, statistical methods, trading rules, portfolio construction, backtesting procedures, and performance measures required to answer these questions.

## 1.5 Research Methodology Overview

The research follows a seven-step quantitative research process: understand the problem and define hypotheses; collect historical cryptocurrency data; explore and visualize the data; clean and transform observations; develop systematic trading strategies; validate them through backtesting; and communicate the empirical findings. The process is designed to separate the discovery of potential statistical relationships from the evaluation of economically meaningful trading performance.

Chapter 2 explains the seven-step methodology and its data-quality and validation principles. Chapter 3 specifies the momentum, mean-reversion, and blended portfolio strategies. Chapter 4 presents the backtesting framework, including execution assumptions, transaction costs, and chronological validation. Chapter 5 evaluates returns, risk, robustness, and the research hypotheses.

## 1.6 Organization of the Research

This report consists of five chapters. Chapter 1 introduces statistical arbitrage, its historical development, the cryptocurrency research setting, the literature foundation, and the research hypotheses and questions. Chapter 2 describes the research methodology. Chapter 3 develops the strategy and portfolio-construction framework. Chapter 4 specifies the backtesting and validation procedures. Chapter 5 presents the performance-evaluation framework and, when the empirical analysis is complete, the findings and conclusions. The supporting bibliography is maintained separately in `docs/references.md`.




