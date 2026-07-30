from trade import Trade
def view_trades(trades):
    print("Trade Summary:")
    for x in trades:
        print(f"Ticker: {x.ticker}, Entry: {x.entry}, Exit: {x.exit}, Shares: {x.shares}, Profit: {x.profit()}")

def add_trade(trades, ticker, entry, exit, shares):
    new_trade = Trade(ticker, entry, exit, shares)
    trades.append(new_trade)
    print(f"Trade for {ticker} added successfully.")

def total_profit(number):
    total = 0
    for x in number:
        total += x.profit()
    return total
