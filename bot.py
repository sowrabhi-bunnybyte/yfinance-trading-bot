import time
from math import floor
from itertools import product
from data_fetcher import fetch_data
from indicators import add_indicators
from strategy import should_buy, should_sell, buy_score
from paper_broker import PaperBroker

# ---------------- CONFIG ----------------
STOCKS = [
    "IRFC.NS", "NBCC.NS", "IOB.NS", "YESBANK.NS",
    "SUZLON.NS", "PNB.NS", "UCOBANK.NS", "SAIL.NS",
    "IDBI.NS", "NHPC.NS", "HUDCO.NS", "BANKINDIA.NS",
    "IOC.NS", "ONGC.NS", "POWERGRID.NS", "BPCL.NS",
    "COALINDIA.NS", "GAIL.NS", "SILVERBEES.NS", "HDFCSILVER.NS"
]

CHECK_INTERVAL = 300  # 5 minutes
broker = PaperBroker(initial_cash=500)

print("Paper Trading Bot Started (5-minute | Multi-stock + Knapsack Allocation | Debug)")

while True:
    buy_candidates = []

    # -------- SCAN ALL STOCKS --------
    for symbol in STOCKS:
        df = fetch_data(symbol, interval="5m", period="2d")
        df = add_indicators(df)
        last = df.iloc[-1]

        print(f"\n{symbol}\n₹{last['Close']:.2f} | RSI {last['rsi']:.2f} | EMA9 {last['ema9']:.2f} | EMA21 {last['ema21']:.2f}")

        # -------- SELL CHECK --------
        if symbol in broker.positions:
            buy_price = broker.positions[symbol]["price"]
            if should_sell(last, buy_price, debug=True):
                broker.sell(symbol, last["Close"])
            continue

        # -------- BUY CHECK --------
        if should_buy(last, debug=True):
            score = buy_score(last)
            buy_candidates.append((symbol, last, score))
            print(f"BUY CANDIDATE → Score {score:.2f}")
        else:
            print("No BUY signal")

    # -------- MULTI-SHARE ALLOCATION (KNAPSACK) --------
    if buy_candidates and broker.cash >= 1:
        print("\nAllocating cash to maximize total score (knapsack style)...")

        symbols = [symbol for symbol, _, _ in buy_candidates]
        prices = [last['Close'] for _, last, _ in buy_candidates]
        scores = [max(score, 0) for _, _, score in buy_candidates]

        # max shares per stock
        max_shares = [floor(broker.cash / price) for price in prices]
        share_ranges = [range(ms + 1) for ms in max_shares]  # 0..max_shares

        best_total_score = -1
        best_combo = None

        # Evaluate all combinations
        for combo in product(*share_ranges):
            total_cost = sum(combo[i] * prices[i] for i in range(len(combo)))
            if total_cost <= broker.cash:
                total_score = sum(combo[i] * scores[i] for i in range(len(combo)))
                if total_score > best_total_score:
                    best_total_score = total_score
                    best_combo = combo

        # Execute the best combination
        if best_combo and best_total_score > 0:
            for i, qty in enumerate(best_combo):
                if qty >= 1:
                    symbol = symbols[i]
                    price = prices[i]
                    print(f"Buying {qty} shares of {symbol} at ₹{price:.2f} | Score {scores[i]:.2f}")
                    broker.buy(symbol, price, qty)
        else:
            print("No feasible buy combination within cash limit")

    else:
        print("\nNo suitable BUY this cycle")

    time.sleep(CHECK_INTERVAL)
