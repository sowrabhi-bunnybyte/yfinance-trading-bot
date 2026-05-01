from paper_broker import buy, sell, cash

buy("IRFC.NS", 95)
sell("IRFC.NS", 97)

print("Final cash:", cash)
