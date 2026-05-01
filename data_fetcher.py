import yfinance as yf
import pandas as pd


def fetch_data(symbol, interval="5m", period="2d"):
    """
    Fetch OHLC data for Indian stocks using Yahoo Finance
    """

    df = yf.download(
        tickers=symbol,
        interval=interval,
        period=period,
        progress=False
    )

    if df.empty:
        raise ValueError(f"No data fetched for {symbol}")

    # Yahoo sometimes returns multi-index columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    # Ensure required column exists
    if "Close" not in df.columns:
        raise ValueError(f"'Close' column missing for {symbol}")

    df = df.dropna()
    return df
