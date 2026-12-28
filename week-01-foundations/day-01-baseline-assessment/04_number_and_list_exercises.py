"""
Day 1 - Simple Number and List Exercises
Program: Tata InnoVent - Week 1 Foundations

Concepts used: lists, for loops, conditionals, sum, average, min/max.
"""

numbers = [14, 7, 22, 9, 31, 18, 4]

print("Original list:", numbers)

# 1. Total sum and average (calculated step by step)
total = 0
for num in numbers:
    total = total + num

average = total / len(numbers)
print(f"Count of numbers: {len(numbers)}")
print(f"Sum: {total}")
print(f"Average: {average:.2f}")

# 2. Find minimum and maximum using a loop
smallest = numbers[0]
largest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num
    if num > largest:
        largest = num

print(f"Smallest number: {smallest}")
print(f"Largest number: {largest}")

# 3. Count how many even and odd numbers are in the list
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Even numbers count: {even_count}")
print(f"Odd numbers count: {odd_count}")

# 4. Build a reversed copy of the list without modifying the original
reversed_list = []
for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

print("Reversed list:", reversed_list)

# 5. Sum of digits of a sample number
sample_num = 2026
digit_sum = 0
temp = sample_num
while temp > 0:
    digit_sum += temp % 10   # Extract the last digit
    temp = temp // 10        # Remove the last digit

print(f"Sum of digits of {sample_num}: {digit_sum}")
