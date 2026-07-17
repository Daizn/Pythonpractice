class Trade:
    def __init__(self, name,entry, exit, shares):
        self.name = name
        self.entry = entry
        self.exit = exit
        self.shares = shares
    def profit(self):
        difference = self.exit - self.entry
        return difference * self.shares
    