import time
def countdown_timer():
    while True:
        value = False
        while not value:
            try:
                minutes = int(input("Enter the number of minutes for the countdown timer: "))
                seconds = int(input("Enter the number of seconds for the countdown timer: "))
                if 0<= seconds < 60 and minutes >= 0:
                    value = True
            except ValueError:
                print("Put a valid number of minutes and seconds (0-59) for the countdown timer.")

        while seconds > 0 or minutes > 0:
            print(f'minutes and seconds remaining: {minutes:02d}:{seconds:02d}')
            time.sleep(1)
            
            seconds -= 1
            if minutes > 0 and seconds < 0:
                seconds = 59
                minutes -= 1
        print('time is up!')
        choice = input('would you like to set another timer? (y/n): ')
        while choice.lower() not in ['y', 'n']:
            print('Invalid input. Please enter "y" or "n".')
            choice = input('would you like to set another timer? (y/n): ')
        if choice.lower() == 'n':
            print('Goodbye!')
            break

countdown_timer()