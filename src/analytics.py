def align_series(instrument_prices, benchmark_prices):
    instrument = {row["date"]: row for row in instrument_prices}
    benchmark = {row["date"]: row for row in benchmark_prices}
    dates = sorted(instrument.keys() & benchmark.keys())
    return [instrument[date] for date in dates], [benchmark[date] for date in dates]


def calculate_period_return(prices):
    first_close = prices[0]["close"]
    if first_close == 0:
        raise ValueError("Period return requires a nonzero first close.")
    return 100 * (prices[-1]["close"] / first_close - 1)


def calculate_base_100(prices):
    first_close = prices[0]["close"]
    if first_close == 0:
        raise ValueError("Base 100 requires a nonzero first close.")
    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": 100 * row["close"] / first_close,
        }
        for row in prices
    ]


def calculate_relative_performance(instrument_return, benchmark_return):
    return instrument_return - benchmark_return
