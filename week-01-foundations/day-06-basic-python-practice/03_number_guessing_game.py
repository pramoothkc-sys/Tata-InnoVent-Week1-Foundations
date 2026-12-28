"""
Day 6 - Program 3: Number Guessing Game
Program: Tata InnoVent - Week 1 Foundations

Uses only Python's built-in 'random' module (no external packages).
The player tries to guess a secret integer between 1 and 50.
"""

import random

print("=== Number Guessing Game ===")
print("I have picked a secret number between 1 and 50.")

secret_number = random.randint(1, 50)
attempts = 0

while True:
    guess_text = input("Enter your guess (or type 'q' to quit): ").strip().lower()

    if guess_text == "q":
        print(f"Game ended. The secret number was {secret_number}.")
        break

    try:
        guess = int(guess_text)
    except ValueError:
        print("Invalid input: please enter a whole number between 1 and 50.")
        continue

    if guess < 1 or guess > 50:
        print("Please keep your guess between 1 and 50.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Too low! Try a higher number.")
    elif guess > secret_number:
        print("Too high! Try a lower number.")
    else:
        print(f"Congratulations! You guessed {secret_number} in {attempts} attempt(s)!")
        break
