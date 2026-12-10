import json
from pathlib import Path

IDENTIFIERS = {"AAPL": "AAPL US Equity", "SP500": "SPX Index"}
APPROVED_SAMPLE = (
    Path(__file__).resolve().parents[2] / "data/sample/bloomberg_reference_sample.json"
)


def normalize_series(series):
    ticker = series["canonical_ticker"]
    return [
        {
            "date": observation["observation_date"],
            "ticker": ticker,
            "open": float(observation["open_value"]),
            "high": float(observation["high_value"]),
            "low": float(observation["low_value"]),
            "close": float(observation["close_value"]),
            "volume": int(observation["volume_value"]),
        }
        for observation in series["observations"]
    ]


def fetch_approved_sample_prices(tickers, path=APPROVED_SAMPLE):
    sample = json.loads(Path(path).read_text(encoding="utf-8"))
    if (
        sample["access_mode"] != "approved_sample"
        or sample["is_live_bloomberg_output"] is not False
    ):
        raise ValueError("Expected the approved teaching sample.")

    by_identifier = {series["provider_identifier"]: series for series in sample["series"]}
    prices = {}
    for ticker in tickers:
        if ticker not in IDENTIFIERS:
            raise ValueError(f"Unknown Bloomberg ticker: {ticker}")
        series = by_identifier.get(IDENTIFIERS[ticker])
        if series is None or series["canonical_ticker"] != ticker or not series["observations"]:
            raise ValueError(f"No approved observations for {ticker}.")
        prices[ticker] = normalize_series(series)
    return prices
