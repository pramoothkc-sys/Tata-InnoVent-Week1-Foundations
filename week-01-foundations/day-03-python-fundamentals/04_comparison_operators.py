"""
Day 3 - Comparison Operators
Program: Tata InnoVent - Week 1 Foundations

Practices ==, !=, >, <, >=, and <= operators.
Every comparison produces a Boolean value: True or False.
"""

print("=== Comparison Operators Demo ===")

try:
    x = float(input("Enter the first number (x): "))
    y = float(input("Enter the second number (y): "))

    print(f"\nx = {x}, y = {y}")
    print(f"Equal to               (x == y): {x == y}")
    print(f"Not equal to           (x != y): {x != y}")
    print(f"Greater than           (x > y) : {x > y}")
    print(f"Less than              (x < y) : {x < y}")
    print(f"Greater than or equal  (x >= y): {x >= y}")
    print(f"Less than or equal     (x <= y): {x <= y}")
except ValueError:
    print("Invalid input: please enter numeric values.")
