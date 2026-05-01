class PaperBroker:
    def __init__(self, initial_cash=500):
        self.cash = float(initial_cash)
        self.positions = {}  # {symbol: {"price": buy_price, "qty": qty}}

    def buy(self, symbol, price, qty=None, allocated_cash=None):
        price = float(price)

        # Determine quantity to buy
        if qty is None:
            if allocated_cash is None:
                print(f"[PAPER] No allocation info to buy {symbol}")
                return False
            qty = int(allocated_cash // price)

        if qty <= 0:
            print(f"[PAPER] Capital too low to buy 1 share of {symbol}")
            return False

        cost = qty * price
        if self.cash < cost:
            print(f"[PAPER] Not enough cash to BUY {symbol}")
            return False

        self.cash -= cost
        if symbol in self.positions:
            # Add to existing position
            self.positions[symbol]["qty"] += qty
            self.positions[symbol]["price"] = price  # update to latest buy price
        else:
            self.positions[symbol] = {"price": price, "qty": qty}

        print(
            f"[PAPER BUY] {symbol} @ ₹{price:.2f} | Qty {qty} | Cash left ₹{self.cash:.2f}"
        )
        return True

    def sell(self, symbol, price):
        price = float(price)

        if symbol not in self.positions:
            print(f"[PAPER] No position to SELL for {symbol}")
            return False

        position = self.positions.pop(symbol)
        qty = position["qty"]
        buy_price = position["price"]

        proceeds = qty * price
        pnl = proceeds - (qty * buy_price)
        self.cash += proceeds

        print(
            f"[PAPER SELL] {symbol} @ ₹{price:.2f} | Qty {qty} | P&L ₹{pnl:.2f} | Cash ₹{self.cash:.2f}"
        )
        return True
