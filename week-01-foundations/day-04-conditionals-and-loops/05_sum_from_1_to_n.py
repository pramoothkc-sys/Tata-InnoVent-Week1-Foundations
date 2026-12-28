"""
Day 4 - Exercise 5: Calculate the Sum of Numbers from 1 to N
Program: Tata InnoVent - Week 1 Foundations

Concepts: while loop accumulator, plus comparison with a for loop.
"""

print("=== Sum of Numbers from 1 to N ===")

try:
    n = int(input("Enter a positive integer N: "))

    if n < 1:
        print("Please enter a positive integer (1 or greater).")
    else:
        # Method 1: while loop
        total_while = 0
        current = 1
        while current <= n:
            total_while += current
            current += 1  # Move to the next number so the loop finishes

        # Method 2: for loop (for learning comparison)
        total_for = 0
        for num in range(1, n + 1):
            total_for += num

        print(f"Sum from 1 to {n} using while loop: {total_while}")
        print(f"Sum from 1 to {n} using for loop  : {total_for}")
except ValueError:
    print("Invalid input: please enter a whole number.")
