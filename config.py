"""
Centralized configuration
Shared research parameters for the cryptocurrency statistical arbitrage project.
Shared assets, dates, minimum history, and strategy assumptions.

V2: Research Enhancements & Out-of-Sample Validation
"""

# Cryptocurrency asset universe
## V1: Original research universe of 8 cryptocurrencies.
## V2: Expanded candidate universe of 50 cryptocurrencies.
### Candidate universe = assets considered for historical data collection. Trading universe = top 40 eligible assets at each rebalance.

# V2 selection methodology:
## 1. Verify historical availability and minimum data coverage.
## 2. Calculate trailing 30-day USDT quote trading volume.
## 3. Rank eligible assets using information available before trading.
## 4. Select up to 40 assets at each rebalance.

# Note:
## This is a provisional candidate list, not a verified historical top-50 universe.
## Notebook 02 must check listings, delistings, data availability, and potential survivorship bias.

SYMBOLS = [
    # Original V1 assets
    "BTCUSDT", "ETHUSDT", "BNBUSDT", "XRPUSDT",
    "ADAUSDT", "SOLUSDT", "DOGEUSDT", "LTCUSDT",

    # Additional V2 candidates
    "TRXUSDT", "DOTUSDT", "LINKUSDT", "AVAXUSDT",
    "MATICUSDT", "ATOMUSDT", "UNIUSDT", "ETCUSDT",
    "XLMUSDT", "BCHUSDT", "FILUSDT", "NEARUSDT",
    "ALGOUSDT", "VETUSDT", "ICPUSDT", "APTUSDT",
    "ARBUSDT", "OPUSDT", "AAVEUSDT", "SANDUSDT",
    "MANAUSDT", "AXSUSDT", "EGLDUSDT", "FTMUSDT",
    "GALAUSDT", "RUNEUSDT", "INJUSDT", "LDOUSDT",
    "CRVUSDT", "SNXUSDT", "COMPUSDT", "MKRUSDT",
    "ZECUSDT", "DASHUSDT", "EOSUSDT", "XTZUSDT",
    "THETAUSDT", "KAVAUSDT", "ZILUSDT", "ENJUSDT",
    "CHZUSDT", "ONEUSDT"
]

# V2 universe selection parameters
## UNIVERSE_SIZE = Maximum number of eligible cryptocurrencies ==> selected at each rebalance based on historical liquidity.

## VOLUME_LOOKBACK_DAYS = Historical window used to rank assets by liquidity==> Volume lookback measures trading activity over a specified historical period.

## Why volume lookback = 30 days?
### 1. Smooths temporary spikes in trading activity.
### 2. Responds to changes in liquidity faster than a much longer window.
### 3. Provides a reasonably stable monthly liquidity measure.

## POINT-IN-TIME SELECTION: Select assets using only information available at the historical decision date.
### Prevents future information from influencing past decisions.

## SURVIVORSHIP BIAS: Occurs when historical research includes only assets that survived ==> until today and excludes failed or delisted assets.
### Can distort historical returns, risk, and drawdowns.

# V2 RESEARCH SAFEGUARDS:
## 1. Use historical listing and trading eligibility.
## 2. Include delisted assets when historical data is available.
## 3. Rank using trailing 30-day historical USDT quote volume.
## 4. Require 180 days of prior observations.
## 5. Never use future data to select historical assets.

# NOTE:
## A retrospectively selected candidate list does not automatically eliminate survivorship bias.
## Rank assets using USDT quote volume rather than raw coin volume.
## Historical ranking must not use future information.

UNIVERSE_SIZE = 40
VOLUME_LOOKBACK_DAYS = 30

# Historical development period
## 2022–2024 is used for development and validation.
START_YEAR, END_YEAR = 2022, 2024
START_MONTH, END_MONTH = 1, 12

# Reserved out-of-sample period
## Holdout begins in 2025.
## Do not use holdout results to choose strategy parameters.
HOLDOUT_START_YEAR = 2025

# Minimum historical observations
## Require 180 prior daily observations for asset eligibility.
## This reduces problems caused by insufficient historical data.
MIN_HISTORY_DAYS = 180

# Transaction costs (basis points ==> 1 basis point = 0.01%).
## COMMISSION: Explicit exchange trading fee ==> 7 bps = 0.07% of traded notional.

## SLIPPAGE: Difference between expected and actual execution price. May reflect spreads, market impact, and execution delays ==> 13 bps = 0.13% of traded notional.

## TOTAL COST: 7 + 13 = 20 bps = 0.20%.
### These are modeled assumptions, not guaranteed actual costs. Backtests must apply them consistently to traded notional.
COMMISSION_BPS = 7
SLIPPAGE_BPS = 13
TOTAL_COST_BPS = COMMISSION_BPS + SLIPPAGE_BPS


# Baseline strategy hypotheses (implementation in Notebook 05).

## MOMENTUM LOOKBACK = 20 DAYS: Measures an asset's return over the previous 20 daily periods.
### Momentum hypothesis: Assets with stronger recent returns may continue outperforming.

## Why momentum lookback = 20?
### Approximately one month of trading days in equity markets.
### Crypto trades seven days a week, so this is a 20-calendar-day
### baseline rather than a full calendar month.

## REVERSAL LOOKBACK = 1 DAY: Measures the previous day's return.
### Reversal hypothesis: Recent losers may rebound, and recent winners may decline.
### Long candidates: recent underperformers.
### Short candidates: recent outperformers.

## Limitation:
### Daily reversal can generate high turnover and trading costs.
### V2 will investigate smoothing, volume conditioning, and less frequent rebalancing.

## BLEND WEIGHT = 0.5
### Original research assumption for combining signals.
### Actual weighting and normalization are implemented in Notebook 05.
MOMENTUM_LOOKBACK_DAYS = 20
REVERSAL_LOOKBACK_DAYS = 1
MOMENTUM_BLEND_WEIGHT = 0.5


# Research safeguards
## Safeguards catch invalid settings before data collection or backtesting.
## assert CONDITION: Raises AssertionError if the condition is False.
## Python can disable assertions in optimized mode.
## The explicit validation function below remains active.

# Ensure development ends before the reserved holdout.
assert 2017 <= START_YEAR <= END_YEAR < HOLDOUT_START_YEAR

# Ensure candidate symbols are not duplicated.
## len(SYMBOLS) = total number of entries.
## set(SYMBOLS) = unique entries.
## Equal lengths mean there are no duplicates.
assert len(SYMBOLS) == len(set(SYMBOLS))

# Ensure the candidate pool contains at least 40 symbols.
## This does not guarantee 40 historically eligible assets.
assert len(SYMBOLS) >= UNIVERSE_SIZE

# Keep target universe between 30 and 50.
assert 30 <= UNIVERSE_SIZE <= 50

# Prevent zero or negative volume lookback periods.
assert VOLUME_LOOKBACK_DAYS >= 1

# Ensure months are valid calendar months.
assert 1 <= START_MONTH <= 12 and 1 <= END_MONTH <= 12

# Ensure the research start does not follow the end.
assert (START_YEAR, START_MONTH) <= (END_YEAR, END_MONTH)


# Reject invalid settings and accidental use of the reserved holdout.
## WHY USE THIS FUNCTION?
### 1. Provides descriptive errors rather than generic assertions.
### 2. Prevents invalid research parameters from being used.
### 3. Makes configuration checks reusable.
### 4. Helps preserve research reproducibility.
### raise ValueError(...) stops execution and explains the problem.

def validate_research_config():

    if not (2017 <= START_YEAR <= END_YEAR < HOLDOUT_START_YEAR):
        raise ValueError("Historical research must end before the 2025 holdout")

    if not (1 <= START_MONTH <= 12 and 1 <= END_MONTH <= 12):
        raise ValueError("Months must be between 1 and 12")

    if (START_YEAR, START_MONTH) > (END_YEAR, END_MONTH):
        raise ValueError("Research start must not follow research end")

    if not SYMBOLS or len(SYMBOLS) != len(set(SYMBOLS)):
        raise ValueError("Research symbols must be nonempty and unique")

    if len(SYMBOLS) < UNIVERSE_SIZE:
        raise ValueError(
            "Candidate universe must contain at least 40 symbols"
        )

    if not 30 <= UNIVERSE_SIZE <= 50:
        raise ValueError("V2 universe size must be between 30 and 50")

    if VOLUME_LOOKBACK_DAYS < 1:
        raise ValueError("Volume lookback must be positive")

    if MIN_HISTORY_DAYS < 1:
        raise ValueError("Minimum history must be positive")

    if COMMISSION_BPS < 0 or SLIPPAGE_BPS < 0:
        raise ValueError("Transaction costs cannot be negative")

    if TOTAL_COST_BPS != COMMISSION_BPS + SLIPPAGE_BPS:
        raise ValueError("Total transaction cost is inconsistent")


# Run validation whenever config.py is loaded.
validate_research_config()


# VERIFICATION IN JUPYTER NOTEBOOK
## Copy and run the following in a Jupyter code cell.

"""
import importlib
import config

importlib.reload(config)
config.validate_research_config()

print("Candidate assets:", len(config.SYMBOLS))
print("Unique assets:", len(set(config.SYMBOLS)))
print("Target trading universe:", config.UNIVERSE_SIZE)
print("Volume lookback:", config.VOLUME_LOOKBACK_DAYS)
"""

# VERIFICATION IN JUPYTER NOTEBOOK: Copy the code below into a Jupyter code cell.
"""
from pathlib import Path
import sys
import importlib

#Locate the project root containing config.py. Path.home() ==> locates yur home directory
project_root = Path.home() / "Desktop" / "p1_stat_arb_crypto"

#Add the project root to Python's module search path. import the config
if str(project_root) not in sys.path:
     sys.path.insert(0, str(project_root))

#Import and reload the shared configuration.
import config
importlib.reload(config)

#Validate research settings.
config.validate_research_config()

print("Candidate assets:", len(config.SYMBOLS))
print("Unique assets:", len(set(config.SYMBOLS)))
print("Target trading universe:", config.UNIVERSE_SIZE)
print("Volume lookback:", config.VOLUME_LOOKBACK_DAYS)
"""

# QUANT INTERVIEW PREPARATION NOTES

# Q1. Why expand the candidate universe and select 40 assets?
## I wanted to increase the cross-sectional breadth of the strategy
## while retaining sufficient liquidity for realistic execution.
## I chose a 40-asset target within the suggested 30–50 range,
## rather than optimizing the number using holdout results.

# Q2. Why use a 30-day volume lookback?
## It smooths temporary trading-volume spikes, responds to
## changing liquidity, and provides a stable historical ranking.
## It is a predefined research assumption, not a proven optimum.

# Q3. Why distinguish candidate universe from trading universe?
## The candidate universe contains assets considered for data collection.
## The trading universe dynamically selects up to 40 eligible assets
## based on historical liquidity at each rebalance.

# Q4. What is point-in-time selection?
## Constructing the investment universe using only information
## available at the historical trading decision date.
## It prevents future information from influencing past decisions.

# Q5. What is survivorship bias?
## A selection error caused by including only assets that survived
## until a later date while excluding failed or delisted assets.
## It can distort estimated performance and risk.

# Q6. Does historical volume ranking eliminate survivorship bias?
## No. Even if ranking uses historical volume, a retrospectively
## chosen candidate list may exclude historically delisted assets.

# Q7. What is the difference between look-ahead and survivorship bias?
## Look-ahead bias occurs when future information influences
## historical decisions.
## Survivorship bias occurs when sample selection depends
## on which assets survived until a later date.

# Q8. How would you reduce survivorship bias?
## Reconstruct historically available exchange trading pairs,
## retain historical data for delisted assets where available,
## enforce historical listing and minimum-history eligibility,
## and rank using trailing volume known at each rebalance.
## Document missing data and remaining limitations.

# Q9. Why are transaction costs important?
## A strategy may generate positive gross returns but negative
## net returns after commissions, slippage, and turnover.
## This is particularly important for daily reversal strategies.

# Q10. What is the limitation of the current V2 candidate list?
## It was assembled retrospectively and has not yet been
## verified against historical exchange listings and delistings.
## Therefore, we cannot yet claim the research is free
## from survivorship bias.

## REVERSAL HYPOTHESIS — V1 AND V2
#
# V1: One-day short-term reversal
# Recent losers may rebound, and recent winners may decline.
# Long candidates: recent underperformers.
# Short candidates: recent outperformers.
#
# V1 finding:
# Daily reversal generated substantial turnover.
# Net performance was approximately -69% under the
# original transaction-cost assumptions.
#
# V2: Liquidity-conditioned short-term reversal
# HYPOTHESIS:
# Short-term reversals may be stronger following
# unusually low-volume price movements.
#
# Conditioning reversal signals on relative volume,
# smoothing signals, and/or reducing rebalancing
# frequency may lower turnover and improve net
# performance relative to the V1 reversal baseline.
#
# V2 research tests:
# 1. Compare reversal signals with and without
#    relative-volume conditioning.
# 2. Test signal smoothing and/or lower rebalance frequency.
# 3. Report turnover alongside gross and net returns.
# 4. Retain transaction-cost assumptions for comparability.
# 5. Select specifications using development/validation
#    data only; keep the holdout untouched.
#
# IMPORTANT:
# Improved net returns are a hypothesis, not a guaranteed
# outcome. Avoid changing parameters based on holdout results.

## 4. Quant interview preparation

##Q: Why did you revise the original reversal hypothesis?**

## My initial strategy tested one-day cross-sectional reversal with daily rebalancing. Although the strategy was economically motivated, its high turnover made net performance unattractive under realistic transaction-cost assumptions. In V2, I investigate whether conditioning on relative volume and reducing unnecessary trading can improve net performance. I preserve the original strategy as a benchmark and compare gross returns, turnover, transaction costs, and net performance.

##Q: Why might low-volume price movements reverse?**

##One possible explanation is that price movements with relatively weak trading participation may reflect temporary liquidity effects rather than broad information-driven repricing. Such movements could be more likely to reverse. However, this mechanism is not universal, and low volume can also increase execution costs. The hypothesis therefore requires empirical testing.

##Q: Why not simply reduce rebalancing frequency?**

##Less frequent trading can reduce turnover and transaction costs, but it may also weaken the short-term reversal signal. The correct question is whether the reduction in costs outweighs any loss of predictive information.

## 5. One research design point

## I suggest testing the enhancements incrementally rather than combining them immediately:

## 1. V1 reversal baseline.
## 2. Volume-conditioned reversal.
## 3. Smoothed reversal.
## 4. Reduced-frequency rebalancing.
## 5. A combined specification, if the individual results justify it.
# This will help us identify **which change actually drives any improvement**, rather than attributing results to several simultaneous modifications.

