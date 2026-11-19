"""
Centralized configuration
Shared research parameters for the cryptocurrency statistical arbitrage project.
Shared assets, dates, minimum history and strategy assumptions
"""

# Cryptocurrency asset universe
SYMBOLS = [
    "BTCUSDT", "ETHUSDT", "BNBUSDT", "XRPUSDT",
    "ADAUSDT", "SOLUSDT", "DOGEUSDT", "LTCUSDT"
]

# Historical development period
START_YEAR, END_YEAR = 2022, 2024
START_MONTH, END_MONTH = 1, 12

# Reserved out-of-sample period
HOLDOUT_START_YEAR = 2025

# Minimum historical observations
MIN_HISTORY_DAYS = 180

# Transaction costs (basis points)
COMMISSION_BPS = 7
SLIPPAGE_BPS = 13
TOTAL_COST_BPS = COMMISSION_BPS + SLIPPAGE_BPS

# Baseline strategy hypotheses (implementation belongs in Notebook 05).
MOMENTUM_LOOKBACK_DAYS = 20
REVERSAL_LOOKBACK_DAYS = 1
MOMENTUM_BLEND_WEIGHT = 0.5

# Research safeguards
assert 2017 <= START_YEAR <= END_YEAR < HOLDOUT_START_YEAR
assert len(SYMBOLS) == 8 and len(set(SYMBOLS)) == 8
assert 1 <= START_MONTH <= 12 and 1 <= END_MONTH <= 12
assert (START_YEAR, START_MONTH) <= (END_YEAR, END_MONTH)

# Reject invalid settings and accidental use of the reserved holdout.
def validate_research_config():
    if not (2017 <= START_YEAR <= END_YEAR < HOLDOUT_START_YEAR):
        raise ValueError("Historical research must end before the 2025 holdout")
    if not (1 <= START_MONTH <= 12 and 1 <= END_MONTH <= 12):
        raise ValueError("Months must be between 1 and 12")
    if (START_YEAR, START_MONTH) > (END_YEAR, END_MONTH):
        raise ValueError("Research start must not follow research end")
    if len(SYMBOLS) != 8 or len(set(SYMBOLS)) != 8:
        raise ValueError("Expected eight distinct research symbols")
    if MIN_HISTORY_DAYS < 1:
        raise ValueError("Minimum history must be positive")
validate_research_config()
