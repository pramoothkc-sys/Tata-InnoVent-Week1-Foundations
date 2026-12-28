"""
Day 1 - Basic Logical Reasoning Exercises
Program: Tata InnoVent - Week 1 Foundations

Concepts used: variables, arithmetic, modulo (%), and if/else logic.
"""

# Exercise 1: Next number in geometric pattern 3, 6, 12, 24, ?
print("=== Exercise 1: Number Pattern ===")
pattern = [3, 6, 12, 24]
next_term = pattern[-1] * 2  # Each term doubles the previous term
print("Pattern:", pattern)
print("Next term:", next_term)

# Exercise 2: Swap two variables using a temporary variable
print("\n=== Exercise 2: Swap Two Numbers ===")
a = 15
b = 25
print(f"Before swap: a = {a}, b = {b}")
temp = a
a = b
b = temp
print(f"After swap:  a = {a}, b = {b}")

# Exercise 3: Check if a number is divisible by both 2 and 3 (i.e., by 6)
print("\n=== Exercise 3: Divisibility Check ===")
test_numbers = [6, 10, 12, 15, 18]
for num in test_numbers:
    if num % 2 == 0 and num % 3 == 0:
        print(f"{num} is divisible by both 2 and 3 (and therefore by 6)")
    else:
        print(f"{num} is NOT divisible by both 2 and 3")

# Exercise 4: Day of the week after N days using modulo 7
print("\n=== Exercise 4: Day of Week Calculation ===")
days_of_week = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]
start_day_index = 1  # Tuesday (0=Monday, 1=Tuesday, ...)
days_later = 10
result_index = (start_day_index + days_later) % 7
print(f"Start day: {days_of_week[start_day_index]}")
print(f"After {days_later} days: {days_of_week[result_index]}")
