import yfinance as yf


YAHOO_SYMBOLS = {"AAPL": "AAPL", "SP500": "^GSPC"}


def normalize_observation(timestamp, row, ticker):
    return {
        "date": timestamp.date().isoformat(),
        "ticker": ticker,
        "open": float(row["Open"]),
        "high": float(row["High"]),
        "low": float(row["Low"]),
        "close": float(row["Close"]),
        "volume": int(row["Volume"]),
    }


def fetch_yahoo_prices(ticker, period="1mo", interval="1d"):
    symbol = YAHOO_SYMBOLS.get(ticker)
    if symbol is None:
        raise ValueError(f"No Yahoo symbol is defined for {ticker}.")

    history = yf.Ticker(symbol).history(period=period, interval=interval, auto_adjust=False)
    if history.empty:
        raise ValueError(f"Yahoo Finance returned no observations for {symbol}.")

    return [normalize_observation(date, row, ticker) for date, row in history.iterrows()]
