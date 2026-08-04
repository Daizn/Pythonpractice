class Trade:
    def __init__(self, ticker,entry, exit, shares):
        self.ticker = ticker
        self.entry = entry
        self.exit = exit
        self.shares = shares
    def profit(self):
        return round((self.exit - self.entry) * self.shares, 2)
    
        
