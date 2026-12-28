"""
Day 6 - Program 1: Simple Calculator
Program: Tata InnoVent - Week 1 Foundations

Menu-driven calculator for addition, subtraction, multiplication, and division.
"""

print("=== Simple Calculator ===")

while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("Enter choice (1-5): ").strip()

    if choice == "5":
        print("Goodbye!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice. Please enter a number from 1 to 5.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input: please enter numeric values.")
        continue

    if choice == "1":
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")
    elif choice == "2":
        result = num1 - num2
        print(f"Result: {num1} - {num2} = {result}")
    elif choice == "3":
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}")
    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
        else:
            result = num1 / num2
            print(f"Result: {num1} / {num2} = {result:.4f}")
