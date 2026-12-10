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
PROVIDER_LABEL = "CSV"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return [normalize_csv_row(row) for row in csv.DictReader(file)]


def normalize_csv_row(row):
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


def describe_prices(prices):
    return {
        "observations": len(prices),
        "first_close": prices[0]["close"],
        "last_close": prices[-1]["close"],
    }


def display_summary(asset, prices, *, unit=""):
    summary = describe_prices(prices)
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Observations : {summary['observations']}")
    print(f"First date   : {prices[0]['date']}")
    print(f"Last date    : {prices[-1]['date']}")
    print(f"First close  : {summary['first_close']:.2f}{unit}")
    print(f"Last close   : {summary['last_close']:.2f}{unit}")


def display_comparison(instrument, benchmark, instrument_prices, benchmark_prices):
    instrument_rows, benchmark_rows = align_series(instrument_prices, benchmark_prices)
    if not instrument_rows:
        raise SystemExit("No common dates for the comparison.")

    instrument_return = calculate_period_return(instrument_rows)
    benchmark_return = calculate_period_return(benchmark_rows)
    relative = calculate_relative_performance(instrument_return, benchmark_return)

    print("=== MarketPulse ===")
    print(f"Provider: {PROVIDER_LABEL}")
    print(f"Period: {LOOKBACK_LABEL}")
    print(f"Interval: {INTERVAL_LABEL}")
    print()
    print("Instrument")
    display_summary(
        instrument,
        instrument_rows,
        unit=f" {instrument['currency']}",
    )
    print(f"Period return: {instrument_return:+.2f}%")
    print()
    print("Benchmark")
    display_summary(benchmark, benchmark_rows)
    print(f"Period return: {benchmark_return:+.2f}%")
    print(f"\nRelative performance: {relative:+.2f} percentage points")
    print("\nBase 100")
    for rows in (instrument_rows, benchmark_rows):
        series = calculate_base_100(rows)
        first, last = series[0], series[-1]
        print(f"{first['ticker']}: {first['value']:.2f} -> {last['value']:.2f}")


def main():
    assets = load_instruments()
    prices = load_prices()
    instrument, benchmark = assets["instrument"], assets["benchmark"]
    display_comparison(
        instrument,
        benchmark,
        filter_prices(prices, instrument["ticker"]),
        filter_prices(prices, benchmark["ticker"]),
    )


if __name__ == "__main__":
    main()
