"""
Day 6 - Program 4: Find the Largest Number in a List
Program: Tata InnoVent - Week 1 Foundations

Finds the largest value step-by-step with a loop (instead of using max()).
"""

print("=== Find the Largest Number in a List ===")

raw_input = input("Enter numbers separated by spaces (e.g., 12 45 7 89 23): ").strip()

if not raw_input:
    print("No numbers were entered.")
else:
    parts = raw_input.split()
    numbers = []
    valid = True

    for item in parts:
        try:
            numbers.append(float(item))
        except ValueError:
            print(f"Invalid value '{item}': please enter only numbers separated by spaces.")
            valid = False
            break

    if valid:
        # Start by assuming the first number is the largest
        largest = numbers[0]
        for num in numbers[1:]:
            if num > largest:
                largest = num

        print(f"Numbers entered : {numbers}")
        print(f"Largest number  : {largest}")
