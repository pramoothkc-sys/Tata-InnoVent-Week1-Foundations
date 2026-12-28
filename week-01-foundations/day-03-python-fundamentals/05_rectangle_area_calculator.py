"""
Day 3 - Practical Program: Rectangle Area and Perimeter Calculator
Program: Tata InnoVent - Week 1 Foundations
"""

print("=== Rectangle Area & Perimeter Calculator ===")

try:
    length = float(input("Enter rectangle length: "))
    width = float(input("Enter rectangle width: "))

    if length <= 0 or width <= 0:
        print("Length and width must be positive numbers.")
    else:
        area = length * width
        perimeter = 2 * (length + width)

        print("\n--- Results ---")
        print(f"Length   : {length}")
        print(f"Width    : {width}")
        print(f"Area     : {area:.2f} sq units")
        print(f"Perimeter: {perimeter:.2f} units")
except ValueError:
    print("Invalid input: please enter numeric values.")
