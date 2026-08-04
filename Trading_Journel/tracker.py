from trade import Trade
import csv

def view_trades(trades):
    print("Trade Summary:")
    for x in trades:
        print(f"Ticker: {x.ticker}, Entry: {x.entry}, Exit: {x.exit}, Shares: {x.shares}, Profit: £{x.profit():.2f}")

def add_trade(trades, ticker, entry, exit, shares):
    new_trade = Trade(ticker, entry, exit, shares)
    trades.append(new_trade)
    print(f"Trade for {ticker} added successfully.")

def total_profit(trades):
    total = 0
    for x in trades:
        total += x.profit()
    return round(total, 2)

def save_trades(trades, filename):
    with open(filename, mode = 'w', newline = '') as file:
        writer = csv.writer(file)
        writer.writerow(['Ticker', 'Entry', 'Exit', 'Shares', 'Profit'])
        for x in trades:
            writer.writerow([x.ticker, x.entry, x.exit, x.shares, x.profit()])

def load_trades(filename):
    trades = []
    try:
        with open(filename, mode= 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                trades.append(Trade(row['Ticker'], float(row['Entry']), float(row['Exit']), int(row['Shares'])))
    except FileNotFoundError:
        print(f"No existing trade file found. Starting with an empty trade list.")
    return trades

def create_trade(trades):
    while True:
        ticker = input('Name of the stock? ')
        if not ticker:
            print('Ticker cannot be empty. Please enter a valid ticker.')
            continue
        try:
            entry = float(input('Entry price? '))
            exit = float(input('Exit price? '))
            shares = int(input('Shares? '))
            add_trade(trades, ticker, entry, exit, shares)
            save_trades(trades, 'trades.csv')
            break
        except ValueError:
            print('Error: Please enter valid numeric values for price and shares.')

def delete_trade(trades):
    if not trades:
        print("No trades available to delete.")
        return
    view_trades(trades)
    while True:
        ticker = input('Enter the ticker of the trade you want to delete: ')
        for index, trade in enumerate(trades):
            if trade.ticker == ticker:
                trades.pop(index)
                print(f'Trade for {ticker} deleted successfully. ')
                save_trades(trades, 'trades.csv')
                return
        print(f'No trade found for ticker: {ticker}. Please try again. ')

def find_trade(trades):
    if not trades:
        print("No trades available to find.")
        return
    while True:
        ticker = input('Enter the ticker of the trade you want to find: ')
        for trade in trades:
            if trade.ticker == ticker:
                print(f"Found trade: Ticker: {trade.ticker}, Entry: {trade.entry}, Exit: {trade.exit}, Shares: {trade.shares}, Profit: {trade.profit()}")
                return
        print(f'No trade found for ticker: {ticker}. Please try again. ')

def edit_trade(trades):
    if not trades:
        print("No trades available to edit.")
        return
    view_trades(trades)
    while True:
        ticker = input('Enter the ticker of the trade you want to edit: ')
        if not any(trade.ticker == ticker for trade in trades):
            print(f'No trade found for ticker: {ticker}. Please try again. ')
            continue
        for trade in trades:
            if trade.ticker == ticker:
                while True:
                    try:
                        x = int(input('\nWhat would you like to do?\n1: Edit Entry \n2: Edit Exit \n3: Edit Shares \n4: Edit All\n5: Exit\n'))
                        if x == 1:
                            new_entry = float(input('Enter new entry price:'))
                            trade.entry = new_entry
                            print(f'Entry price for {ticker} updated to {new_entry}.')
                            
                        elif x == 2:
                            new_exit = float(input('Enter new exit price:'))
                            trade.exit = new_exit
                            print(f'Exit price for {ticker} updated to {new_exit}.')
                            
                        elif x == 3:
                            new_shares = int(input('Enter new number of shares:'))
                            trade.shares = new_shares
                            print(f'Number of shares for {ticker} updated to {new_shares}.')
                            
                        elif x == 4:
                            new_entry = float(input('Enter new entry price:'))
                            new_exit = float(input('Enter new exit price:'))
                            new_shares = int(input('Enter new number of shares:'))
                            trade.entry = new_entry
                            trade.exit = new_exit
                            trade.shares = new_shares
                            print(f'Trade for {ticker} updated to Entry: {new_entry}, Exit: {new_exit}, Shares: {new_shares}.')                            

                        elif x == 5:
                            print('Exiting edit menu.')
                            save_trades(trades, 'trades.csv')
                            return
                        else:
                            print('Invalid input. Please enter a number between 1 and 5.')
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
                    