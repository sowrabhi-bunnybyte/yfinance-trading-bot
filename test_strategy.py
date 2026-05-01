from data import fetch_data
from indicators import add_indicators
from strategy import buy_signal

df = fetch_data("IRFC.NS")
df = add_indicators(df)

if buy_signal(df):
    print("BUY SIGNAL DETECTED")
else:
    print("NO BUY SIGNAL")
