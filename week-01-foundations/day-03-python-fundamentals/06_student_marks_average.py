"""
Day 3 - Practical Program: Student Marks Average
Program: Tata InnoVent - Week 1 Foundations

Calculates total, average, and percentage for 5 subjects (out of 100 each).
"""

print("=== Student Marks Average Calculator ===")

student_name = input("Enter student name: ")

try:
    marks = []
    for subject_number in range(1, 6):
        score = float(input(f"Enter marks for Subject {subject_number} (0-100): "))
        if score < 0 or score > 100:
            print("Warning: marks should be between 0 and 100.")
        marks.append(score)

    total = sum(marks)
    average = total / len(marks)
    percentage = (total / 500) * 100  # 5 subjects x 100 marks each

    print("\n--- Marks Summary ---")
    print(f"Student    : {student_name}")
    print(f"Marks      : {marks}")
    print(f"Total      : {total:.2f} / 500")
    print(f"Average    : {average:.2f}")
    print(f"Percentage : {percentage:.2f}%")
except ValueError:
    print("Invalid input: please enter numeric marks.")
