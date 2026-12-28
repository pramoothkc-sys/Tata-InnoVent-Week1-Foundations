"""
Day 3 - Input, Output, and Type Conversion
Program: Tata InnoVent - Week 1 Foundations

Shows why input() values must be converted before doing arithmetic.
"""

print("=== Input, Output & Type Conversion ===")

# input() always returns a string (str)
name = input("Enter your name: ")
age_text = input("Enter your age (whole number): ")
height_text = input("Enter your height in cm (e.g., 170.5): ")

print("\nBefore conversion:")
print("age_text type   :", type(age_text))
print("height_text type:", type(height_text))

try:
    # Convert strings into numeric types
    age = int(age_text)
    height_cm = float(height_text)
    height_m = height_cm / 100

    print("\nAfter conversion:")
    print("age type        :", type(age))
    print("height_cm type  :", type(height_cm))

    print(f"\nHello, {name}!")
    print(f"Next year you will be {age + 1} years old.")
    print(f"Your height is approximately {height_m:.2f} meters.")
except ValueError:
    # Triggered if the user types non-numeric text for age or height
    print("\nInvalid input: please enter a whole number for age and a number for height.")
