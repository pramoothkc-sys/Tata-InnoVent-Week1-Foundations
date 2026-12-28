"""
Day 4 - Exercise 4: Print a Multiplication Table
Program: Tata InnoVent - Week 1 Foundations

Concepts: for loop with range(), f-strings.
"""

print("=== Multiplication Table Generator ===")

try:
    number = int(input("Enter the number for the table: "))
    limit = int(input("Print table up to (default 10, enter a positive integer): "))

    if limit <= 0:
        print("Limit must be a positive integer. Using 10.")
        limit = 10

    print(f"\nMultiplication Table for {number} (1 to {limit}):")
    for i in range(1, limit + 1):
        print(f"{number} x {i:2d} = {number * i}")
except ValueError:
    print("Invalid input: please enter whole numbers.")
