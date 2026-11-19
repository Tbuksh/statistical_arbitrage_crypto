"""
Modularity and code reuse
Reusable helpers extracted from this project
Reusable download, parsing, and other helper functions

"""

# Libraries and functions
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import zipfile
import pandas as pd
from config import HOLDOUT_START_YEAR

#
KLINE_COLUMNS = [
    "open_time", "open", "high", "low", "close",
    "volume", "close_time", "quote_volume",
    "trade_count", "taker_base_volume",
    "taker_quote_volume", "ignore",
]

# Find the repository root by its notebooks/ folder; fail if not found
def get_project_root(start=None):
    working_dir = Path(start or Path.cwd()).resolve()
    for candidate in (working_dir, *working_dir.parents):
        if (candidate / "notebooks").is_dir():
            return candidate
    raise FileNotFoundError(
        "Cannot locate repository root (expected a notebooks/ directory). "
        "Run from within the repository or pass its path to get_project_root()."
    )

# Yield inclusive year/month pairs, excluding the reserved holdout.
def months_between(start_year, end_year, start_month=1, end_month=12):
    if not (2017 <= start_year <= end_year < HOLDOUT_START_YEAR):
        raise ValueError("Requested months enter the reserved holdout")
    if not (1 <= start_month <= 12 and 1 <= end_month <= 12):
        raise ValueError("Invalid month")
    if (start_year, start_month) > (end_year, end_month):
        raise ValueError("Start date follows end date")
    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            if year == start_year and month < start_month:
                continue
            if year == end_year and month > end_month:
                continue
            yield year, month

# Build a Binance Spot monthly 1d kline archive URL.
def archive_url(symbol, year, month):
    if not (2017 <= year < HOLDOUT_START_YEAR and 1 <= month <= 12):
        raise ValueError("Archive date is invalid or belongs to the locked holdout")
    filename = f"{symbol}-1d-{year}-{month:02d}.zip"
    return (
        "https://data.binance.vision/data/spot/monthly/"
        f"klines/{symbol}/1d/{filename}"
    )

# Return (CSV bytes, status, detail); preserve Notebook labels
def fetch_archive(symbol, year, month, timeout=25):
    url = archive_url(symbol, year, month)
    try:
        request = Request(url, headers={"User-Agent": "academic-research/1.0"})
        with urlopen(request, timeout=timeout) as response:
            payload = response.read()
        with zipfile.ZipFile(BytesIO(payload)) as archive:
            csv_files = [name for name in archive.namelist()
                         if name.lower().endswith(".csv")]
            if len(csv_files) != 1:
                raise ValueError(f"Expected one CSV, found {len(csv_files)}")
            raw = archive.read(csv_files[0])
        return raw, "ok", ""
    except HTTPError as exc:
        status = "not_found" if exc.code == 404 else "http_error"
        return None, status, str(exc.code)
    except (URLError, TimeoutError, zipfile.BadZipFile,
            ValueError, OSError) as exc:
        return None, "download_error", str(exc)[:160]


# Parse Binance daily kline CSV into the existing Notebook OHLCV schema
def parse_daily_bars(raw, symbol):
    frame = pd.read_csv(BytesIO(raw), header=None, dtype=str)
    if frame.empty:
        raise ValueError("Empty archive")
    if str(frame.iloc[0, 0]).strip().lower() == "open_time":
        frame = frame.iloc[1:].reset_index(drop=True)
    if frame.shape[1] < 11:
        raise ValueError("Unexpected kline schema")
    frame = frame.iloc[:, :min(frame.shape[1], 12)].copy()
    frame.columns = KLINE_COLUMNS[:frame.shape[1]]
    ts = pd.to_numeric(frame["open_time"], errors="coerce")
    dates = []
    for value in ts:
        if pd.isna(value):
            dates.append(pd.NaT)
        else:
            unit = "us" if value >= 1e14 else "ms"
            dates.append(pd.to_datetime(int(value), unit=unit, utc=True))
    frame["date"] = pd.to_datetime(dates, utc=True)
    for field in ["open", "high", "low", "close", "volume", "quote_volume"]:
        frame[field] = pd.to_numeric(frame[field], errors="coerce")
    frame["symbol"] = symbol
    return frame[["symbol", "date", "open", "high", "low", "close",
                  "volume", "quote_volume"]]


# Calculate simple percentage returns.
def calculate_returns(prices):
    return prices.pct_change()

# Count duplicate observations using specified columns.
def validate_duplicates(df, columns):
    return df.duplicated(subset=columns).sum()
