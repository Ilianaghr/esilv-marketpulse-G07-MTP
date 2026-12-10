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
        return [{**row, "close": float(row["close"])} for row in csv.DictReader(file)]


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def display_market_summary(asset, prices, show_currency):
    currency = f" {asset['currency']}" if show_currency else ""
    print(f"{asset['ticker']} - {asset['name']}")
    print(f"Observations : {len(prices)}")
    print(f"First date   : {prices[0]['date']}")
    print(f"Last date    : {prices[-1]['date']}")
    print(f"First close  : {prices[0]['close']:.2f}{currency}")
    print(f"Last close   : {prices[-1]['close']:.2f}{currency}")


def main():
    instruments = load_instruments()
    prices = load_prices()
    print("=== MarketPulse ===")
    print(f"Period   : {LOOKBACK_LABEL}")
    print(f"Interval : {INTERVAL_LABEL}")
    for role in ("instrument", "benchmark"):
        asset = instruments[role]
        print()
        print(role.capitalize())
        display_market_summary(asset, filter_prices(prices, asset["ticker"]), role == "instrument")


if __name__ == "__main__":
    main()
