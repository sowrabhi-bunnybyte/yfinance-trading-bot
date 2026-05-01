from data import fetch_data

symbol = "IRFC.NS"   # Indian PSU, low price
df = fetch_data(symbol)

print(df.tail())
