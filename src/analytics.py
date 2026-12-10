def align_series(instrument_prices, benchmark_prices):
    """Keep the observations present in both series, in date order."""
    instrument_by_date = {row["date"]: row for row in instrument_prices}
    benchmark_by_date = {row["date"]: row for row in benchmark_prices}
    dates = sorted(instrument_by_date.keys() & benchmark_by_date.keys())
    return (
        [instrument_by_date[date] for date in dates],
        [benchmark_by_date[date] for date in dates],
    )


def calculate_period_return(prices):
    initial_close = prices[0]["close"]
    change = prices[-1]["close"] - initial_close
    return 100 * change / initial_close


def calculate_base_100(prices):
    initial_close = prices[0]["close"]
    return [
        {"date": row["date"], "ticker": row["ticker"], "value": 100 * row["close"] / initial_close}
        for row in prices
    ]


def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return
