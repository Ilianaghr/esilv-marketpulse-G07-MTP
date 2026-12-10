import csv
import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


DATA_DIR = Path("data/sample")

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return [normalize_price_row(row) for row in csv.DictReader(file)]


def normalize_price_row(row):
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(row["volume"]),
    }


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def display_market_summary(asset, prices, show_currency):
    currency = f" {asset['currency']}" if show_currency else ""
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Market       : {asset['market']}")
    print(f"Observations : {len(prices)}")
    print(f"First date   : {prices[0]['date']}")
    print(f"Last date    : {prices[-1]['date']}")
    print(f"First close  : {prices[0]['close']:.2f}{currency}")
    print(f"Last close   : {prices[-1]['close']:.2f}{currency}")


def compare_market(assets, prices):
    instrument = assets["instrument"]
    benchmark = assets["benchmark"]
    instrument_prices, benchmark_prices = align_series(
        prices[instrument["ticker"]], prices[benchmark["ticker"]]
    )
    if not instrument_prices:
        raise ValueError("No common observation dates.")

    instrument_return = calculate_period_return(instrument_prices)
    benchmark_return = calculate_period_return(benchmark_prices)
    return {
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_prices": instrument_prices,
        "benchmark_prices": benchmark_prices,
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(instrument_return, benchmark_return),
        "instrument_base_100": calculate_base_100(instrument_prices),
        "benchmark_base_100": calculate_base_100(benchmark_prices),
    }


def display_comparison(snapshot):
    print("=== MarketPulse ===")
    print(f"Period   : {LOOKBACK_LABEL}")
    print(f"Interval : {INTERVAL_LABEL}")
    for role in ("instrument", "benchmark"):
        print()
        print(role.capitalize())
        display_market_summary(snapshot[role], snapshot[f"{role}_prices"], role == "instrument")
        print(f"Period return: {snapshot[f'{role}_return']:+.2f}%")

    print()
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} percentage points")
    print("Base 100")
    for role in ("instrument", "benchmark"):
        rows = snapshot[f"{role}_base_100"]
        print(f"{snapshot[role]['ticker']}: {rows[0]['value']:.2f} -> {rows[-1]['value']:.2f}")


def main():
    assets = load_instruments()
    rows = load_prices()
    prices = {asset["ticker"]: filter_prices(rows, asset["ticker"]) for asset in assets.values()}
    display_comparison(compare_market(assets, prices))


if __name__ == "__main__":
    main()
