def is_tradeable(price, rsi):
    if price < 10 or price > 200:
        return False
    if rsi > 75 or rsi < 25:
        return False
    return True
