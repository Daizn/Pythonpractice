from tracker import edit_trade, view_trades, total_profit, load_trades, create_trade, delete_trade, find_trade
trades = load_trades('trades.csv')
while True:
    try:
        x = int(input('\nWhat would you like to do? \n1: View trades \n2: Add trades \n3: Profit made\n4: Delete trade\n5: Find trade\n6: Edit trade\n7: Exit\n'))
        if x==1:
            view_trades(trades)

        elif x==2:
            create_trade(trades)

        elif x==3:
            print(f'Total profit: £{total_profit(trades):.2f}')

        elif x==4:
            delete_trade(trades)

        elif x==5:
            find_trade(trades)

        elif x==6:
            edit_trade(trades)

        elif x==7:
            print('Program closed.')
            break

        else:
            print('Invalid')

    except ValueError:
        print('Invalid input. Please enter a number between 1 and 7.')