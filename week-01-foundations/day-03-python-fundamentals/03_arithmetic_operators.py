"""
Day 3 - Arithmetic Operators
Program: Tata InnoVent - Week 1 Foundations

Practices +, -, *, /, //, %, and ** on two numbers.
"""

print("=== Arithmetic Operators Demo ===")

try:
    a = float(input("Enter the first number (a): "))
    b = float(input("Enter the second number (b): "))

    print(f"\na = {a}, b = {b}")
    print(f"Addition       (a + b)  = {a + b}")
    print(f"Subtraction    (a - b)  = {a - b}")
    print(f"Multiplication (a * b)  = {a * b}")
    print(f"Power          (a ** b) = {a ** b}")

    # Division operators fail if b is zero, so check first
    if b != 0:
        print(f"Division       (a / b)  = {a / b:.4f}")
        print(f"Floor Division (a // b) = {a // b}")
        print(f"Modulus        (a % b)  = {a % b}")
    else:
        print("Division, Floor Division, and Modulus are undefined when b is 0.")
except ValueError:
    print("Invalid input: please enter numeric values.")
