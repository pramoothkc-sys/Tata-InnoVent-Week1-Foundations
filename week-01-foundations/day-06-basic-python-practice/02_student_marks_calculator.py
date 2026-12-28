"""
Day 6 - Program 2: Student Marks Calculator
Program: Tata InnoVent - Week 1 Foundations

Calculates total, average, percentage, pass/fail status, and grade
for a student across the chosen number of subjects (out of 100 each).
"""

print("=== Student Marks Calculator ===")

student_name = input("Enter student name: ").strip()

try:
    num_subjects = int(input("Enter number of subjects: "))
    if num_subjects <= 0:
        print("Number of subjects must be at least 1.")
    else:
        marks = []
        valid_input = True

        for i in range(1, num_subjects + 1):
            score = float(input(f"Enter marks for subject {i} (0-100): "))
            if score < 0 or score > 100:
                print("Invalid marks: each mark must be between 0 and 100.")
                valid_input = False
                break
            marks.append(score)

        if valid_input:
            total = sum(marks)
            max_total = num_subjects * 100
            average = total / num_subjects
            percentage = (total / max_total) * 100

            # Student passes only if every subject score is >= 35
            all_passed = True
            for score in marks:
                if score < 35:
                    all_passed = False
                    break

            if not all_passed:
                grade = "F (Fail)"
            elif percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 50:
                grade = "D"
            else:
                grade = "E (Pass)"

            print("\n--- Student Result Sheet ---")
            print(f"Name       : {student_name}")
            print(f"Marks      : {marks}")
            print(f"Total      : {total:.2f} / {max_total}")
            print(f"Average    : {average:.2f}")
            print(f"Percentage : {percentage:.2f}%")
            print(f"Result     : {'Pass' if all_passed else 'Fail'}")
            print(f"Grade      : {grade}")
except ValueError:
    print("Invalid input: please enter valid numbers.")
