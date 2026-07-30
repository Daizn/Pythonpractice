from trade import Trade
from tracker import view_trades, add_trade, total_profit
import time
trade1 = Trade("NVDA", 150, 160, 10)
trade2 = Trade("AAPL", 200, 190, 5)
trade3 = Trade("TSLA", 700, 750, 2)
trades = [trade1, trade2, trade3]
while True:
    x = int(input('\nWhat would you like to do? \n1: View trades \n2: Add trades \n3: Profit made\n4: Exit\n'))
    if x==1:
        view_trades(trades)

    elif x==2:
        a = str(input('Name of the stock? '))
        while True:
            try:
                b = float(input('Entry price? '))
                c = float(input('Exit price? '))
                d = int(input('Shares? '))
                add_trade(trades,a,b,c,d)
                break
            except ValueError:
                print('Error ')

    elif x==3:
        print(total_profit(trades))
        input("\nPress Enter to continue...")

    elif x==4:
        print('Program closed.')
        break
    else:
        print('Invalid')
        input("\nPress Enter to continue...")