#Build a guessing game for a stall.
#The computer picks a number from 1 to 50.
#The player has 6 tries. After each guess, print "Too high" or "Too low" and the tries left.
#Print win or lose at the end.
#Put it all in play() and ask "Play again? (y/n)".
#Letters or empty input must not crash the game.

import random

def play():
    number = random.randint(1,50)
    tries = 1
    while(tries<=6):
        guess = int(input(f"Guess a number between 1 and 50 (Try {tries}/6): "))
        if(guess<1 or guess>50):
            print("Please enter a number between 1 and 50.")
            continue
        if(guess<number):
            print("Too low!")
        elif(guess>number):
            print("Too high!")
        else:
            print("You win!")
            return
        tries += 1

    print("You lose!")

play()
