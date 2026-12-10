from pathlib import Path
import csv
import json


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
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def describe_prices(prices):
    return {
        "observations": len(prices),
        "first_close": float(prices[0]["close"]),
        "last_close": float(prices[-1]["close"]),
    }


def display_summary(asset, prices, *, unit=""):
    summary = describe_prices(prices)
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Observations : {summary['observations']}")
    print(f"First close  : {summary['first_close']:.2f}{unit}")
    print(f"Last close   : {summary['last_close']:.2f}{unit}")


def main():
    instruments = load_instruments()
    prices = load_prices()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    print("=== MarketPulse ===")
    print(f"Period: {LOOKBACK_LABEL}")
    print(f"Interval: {INTERVAL_LABEL}")
    print()
    print("Instrument")
    display_summary(
        instrument,
        filter_prices(prices, instrument["ticker"]),
        unit=f" {instrument['currency']}",
    )
    print()
    print("Benchmark")
    display_summary(benchmark, filter_prices(prices, benchmark["ticker"]))


if __name__ == "__main__":
    main()
