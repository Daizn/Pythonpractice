import time
def get_time():
    while True:
        try:
            minutes = int(input("Enter the number of minutes for the countdown timer: "))
            seconds = int(input("Enter the number of seconds for the countdown timer: "))
            if 0 <= seconds < 60 and minutes >= 0:
                return minutes, seconds
        except ValueError:
            print("Put a valid number of minutes and seconds (0-59) for the countdown timer.")

def countdown_timer(minutes,seconds):
    while seconds > 0 or minutes > 0:
        print(f'minutes and seconds remaining: {minutes:02d}:{seconds:02d}')
        time.sleep(1)
        if seconds > 0:
            seconds -= 1
        else:
            minutes -= 1
            seconds = 59
    print('time is up!')
        

def play_again():
    while True:
        choice = input("Do you want to play again? (y/n): ").lower()
        if choice not in ['y', 'n']:
            print("Invalid input. Please enter 'y' for yes or 'n' for no.")
        elif choice == 'y':
            return True
        else:      
            print("Thank you for using the countdown timer. Goodbye!")
            return False

def main():
    while True:
        minutes, seconds = get_time()
        countdown_timer(minutes, seconds)
        if not play_again():
            break
        
main()