import yfinance as yf
import pandas as pd

def fetch_data(symbol, period="5d", interval="5m"):
    df = yf.download(
        symbol,
        period=period,
        interval=interval,
        progress=False
    )

    # FIX: Flatten columns if needed
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.dropna()

    return df
