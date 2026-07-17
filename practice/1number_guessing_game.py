import random
def guess_number(max_number, guesses):
    n = random.randint(1, max_number)
    for i in range(guesses):
        t = int(input('Enter number {}: '.format(i+1)))
        if t == n:
            print(f'You guessed it in {i+1}!')
            break
        elif t < n:
            print('Too low!')
        else:
            print('Too high!')
    else:
        print(f'Sorry, the number was {n}.')
    


def first_game():
    retry = 'yes'
    while retry == 'yes':
        difficulty = input('Choose difficulty (easy, medium, hard): ').strip().lower()
        while difficulty not in ['easy', 'medium', 'hard']:
            print('Invalid difficulty level.')
            difficulty = input('Choose difficulty (easy, medium, hard): ').strip().lower()
            
        if difficulty == 'easy':
            guess_number(10, 3)
        elif difficulty == 'medium':
            guess_number(50, 5)

        elif difficulty == 'hard':
            guess_number(100, 7)
            
        retry = input('Do you want to play again? (yes/no): ').strip().lower()
        while retry not in ['yes', 'no']:
            print('Invalid input. Please enter "yes" or "no".')
            retry = input('Do you want to play again? (yes/no): ').strip().lower()
    print('Thanks for playing!')


        
        
first_game()
'''
Future improvements:
1. Show remaining guesses
2. Add better win/lose messages
3. Handle invalid number inputs (try/except)
4. Add a scoring system
5. Track statistics (wins, losses, average guesses)
6. Save high scores to a file
7. Add player names
8. Create a GUI version
'''