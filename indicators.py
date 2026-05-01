import ta

def add_indicators(df):
    df = df.copy()

    close = df["Close"].astype(float)

    df["rsi"] = ta.momentum.RSIIndicator(
        close=close,
        window=14
    ).rsi()

    df["ema9"] = ta.trend.EMAIndicator(
        close=close,
        window=9
    ).ema_indicator()

    df["ema21"] = ta.trend.EMAIndicator(
        close=close,
        window=21
    ).ema_indicator()

    return df
