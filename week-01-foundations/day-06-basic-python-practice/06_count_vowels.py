"""
Day 6 - Program 6: Count Vowels in a String
Program: Tata InnoVent - Week 1 Foundations

Counts total vowels and shows the count for each vowel (a, e, i, o, u).
"""

print("=== Vowel Counter ===")

text = input("Enter a word or sentence: ")

vowels = "aeiou"
vowel_counts = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
total_vowels = 0

# Convert to lowercase so both uppercase and lowercase vowels are counted
for char in text.lower():
    if char in vowels:
        vowel_counts[char] += 1
        total_vowels += 1

print(f"\nOriginal text : {text}")
print(f"Total vowels  : {total_vowels}")
print("Breakdown:")
for vowel in vowels:
    print(f"  {vowel} : {vowel_counts[vowel]}")
