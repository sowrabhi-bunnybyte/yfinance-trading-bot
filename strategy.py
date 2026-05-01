def should_buy(row, debug=True):
    """
    Returns True if buy conditions met. Also returns debug info.
    """
    rsi_ok = 40 <= row["rsi"] <= 60   # relaxed RSI
    ema_ok = row["ema9"] >= row["ema21"]

    if debug:
        print(
            f"BUY CHECK → RSI_OK={rsi_ok}, EMA_OK={ema_ok}, "
            f"RSI={row['rsi']:.2f}, EMA9={row['ema9']:.2f}, EMA21={row['ema21']:.2f}"
        )

    return rsi_ok and ema_ok


def should_sell(row, buy_price, debug=True):
    """
    Returns True if sell conditions met
    """
    if row["rsi"] >= 65:
        if debug:
            print("SELL CHECK → RSI too high")
        return True

    if row["Close"] <= buy_price * 0.985:
        if debug:
            print("SELL CHECK → Stoploss hit")
        return True

    return False


def buy_score(row):
    """
    Score used to rank multi-stock buy candidates
    """
    trend_strength = (row["ema9"] - row["ema21"]) * 100
    rsi_balance = -abs(row["rsi"] - 50)
    return trend_strength + rsi_balance
