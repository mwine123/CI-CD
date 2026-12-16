# This is a simple implementation of the Cows and Bulls game in Python. The game generates a random 4-digit number, and the player has to guess it. For each guess, the program provides feedback in terms of "cows" (correct digits in the correct position) and "bulls" (correct digits but in the wrong position).

import random

def compare_numbers(number, user_guess):
    cowbull = [0,0]
    for i in range(len(str(number))):
        if str(number)[i] == str(user_guess)[i]:
            cowbull[0] += 1  # Cows
        elif str(user_guess)[i] in str(number):
            cowbull[1] += 1  # Bulls
    return cowbull

if __name__ == "__main__":
    number = random.randint(1000, 9999)
    attempts = 0
    print("Welcome to the Cows and Bulls game!")
    print("I have generated a 4-digit number. Try to guess it!")

    while True:
        user_guess = input("Enter your guess (4 digits): ")
        # Validate the input to ensure it's a 4-digit number
        if len(user_guess) != 4 or not user_guess.isdigit():
            print("Please enter a valid 4-digit number.")
            continue

        attempts += 1
        cows, bulls = compare_numbers(number, user_guess)
        print(f"Cows: {cows}, Bulls: {bulls}")

        if cows == 4:
            print(f"Congratulations! You've guessed the number {number} in {attempts} attempts.")
            break
