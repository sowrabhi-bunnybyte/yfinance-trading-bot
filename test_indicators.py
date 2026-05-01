from data import fetch_data
from indicators import add_indicators

df = fetch_data("IRFC.NS")
df = add_indicators(df)

print(df[["Close", "rsi", "ema9", "ema21"]].tail())