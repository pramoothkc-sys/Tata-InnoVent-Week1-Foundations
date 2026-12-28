"""
Day 4 - Exercise 2: Identify Positive, Negative, or Zero
Program: Tata InnoVent - Week 1 Foundations

Concepts: if / elif / else, float conversion.
"""

print("=== Positive, Negative, or Zero Checker ===")

try:
    number = float(input("Enter any number: "))

    if number > 0:
        print(f"{number} is Positive.")
    elif number < 0:
        print(f"{number} is Negative.")
    else:
        print("The number is Zero.")
except ValueError:
    print("Invalid input: please enter a valid number.")
