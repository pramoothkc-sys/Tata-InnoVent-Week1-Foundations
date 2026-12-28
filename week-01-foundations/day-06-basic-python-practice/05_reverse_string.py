"""
Day 6 - Program 5: Reverse a String
Program: Tata InnoVent - Week 1 Foundations

Demonstrates two ways to reverse text in Python:
1. Using a for loop.
2. Using slicing (text[::-1]).
"""

print("=== Reverse a String ===")

text = input("Enter a word or sentence: ")

# Method 1: Reverse character by character using a loop
reversed_loop = ""
for char in text:
    reversed_loop = char + reversed_loop

# Method 2: Reverse using Python slicing
reversed_slice = text[::-1]

print(f"Original text          : {text}")
print(f"Reversed (using loop)  : {reversed_loop}")
print(f"Reversed (using slice) : {reversed_slice}")
