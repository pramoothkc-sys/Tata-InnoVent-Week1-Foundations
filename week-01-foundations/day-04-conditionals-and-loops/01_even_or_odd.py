"""
Day 4 - Exercise 1: Check Whether a Number is Even or Odd
Program: Tata InnoVent - Week 1 Foundations

Concepts: if / else, int conversion, modulus (%) operator.
"""

print("=== Even or Odd Checker ===")

try:
    number = int(input("Enter an integer: "))

    # An integer is even when divided by 2 with remainder 0
    if number % 2 == 0:
        print(f"{number} is Even.")
    else:
        print(f"{number} is Odd.")
except ValueError:
    print("Invalid input: please enter a whole number (integer).")
