"""
Day 4 - Exercise 3: Find the Largest of Three Numbers
Program: Tata InnoVent - Week 1 Foundations

Concepts: if / elif / else, comparison operators, logical 'and'.
"""

print("=== Largest of Three Numbers ===")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))

    # Compare each number against the other two using >= to handle ties
    if num1 >= num2 and num1 >= num3:
        largest = num1
    elif num2 >= num1 and num2 >= num3:
        largest = num2
    else:
        largest = num3

    print(f"The numbers are: {num1}, {num2}, {num3}")
    print(f"The largest number is: {largest}")
except ValueError:
    print("Invalid input: please enter numeric values.")
