"""
Day 1 - Output Prediction Verification Script
Program: Tata InnoVent - Week 1 Foundations

Run this file AFTER completing the predictions in
01_baseline_quiz_and_output_prediction.md.
"""

print("=== Snippet 1: Arithmetic operators ===")
x = 10
y = 3
# + adds, // gives whole-number quotient, % gives remainder
print(x + y, x // y, x % y)

print("\n=== Snippet 2: String repetition and length ===")
name = "Tata"
print(name * 2)
print(len(name))

print("\n=== Snippet 3: String concatenation vs integer addition ===")
a = "5"
b = "7"
print(a + b)              # Joins two strings -> "57"
print(int(a) + int(b))    # Converts to integers and adds -> 12

print("\n=== Snippet 4: Conditional branching ===")
marks = 72
if marks >= 80:
    print("Distinction")
elif marks >= 60:
    print("First Class")
else:
    print("Pass")

print("\n=== Snippet 5: Loop accumulator ===")
numbers = [2, 4, 6, 8]
total = 0
for n in numbers:
    total = total + n
print(total)
