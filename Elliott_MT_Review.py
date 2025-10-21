"""
Schuyler Elliott
COP 1000 - (1)
10/4/25
This program simulates a simple lottery draw, allows the user to guess one
number, and gives feedback based on the guess.
"""
# Lottery draw

import random
MIN_NUMBER = 1
MAX_NUMBER = 50
winning_number = random.randint(MIN_NUMBER, MAX_NUMBER)

attempts = 1
max_attempts = 3
guessed_correctly = False

while attempts <= max_attempts and not guessed_correctly:
    user_guess_raw = input(f"Attempt {attempts}: Guess a number between {MIN_NUMBER} and {MAX_NUMBER}: ")

    try:
        user_guess_number = int(user_guess_raw)

        if user_guess_number < MIN_NUMBER or user_guess_number > MAX_NUMBER:
            print(f"Error: Your guess must be between {MIN_NUMBER} and {MAX_NUMBER}.")
            is_valid = False
        else:
            print(f"Your guess of {user_guess_number} is valid.")
            is_valid = True

        if is_valid:
            if user_guess_number == winning_number:
                print("🎊 Congratulations! You guessed the winning number!")
                guessed_correctly = True
            elif user_guess_number < winning_number:
                print("Too Low! The winning number is higher.")
            else:
                print("Too High! The winning number is lower.")

    except ValueError:
        print("Invalid input! Please enter a number.")

    attempts += 1

if not guessed_correctly:
    print(f"Sorry, you've used all {max_attempts} attempts. The winning number was {winning_number}.")


