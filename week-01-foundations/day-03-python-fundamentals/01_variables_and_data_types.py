"""
Day 3 - Variables and Data Types
Program: Tata InnoVent - Week 1 Foundations

Demonstrates Python's four basic built-in data types:
int, float, str, and bool.
"""

# Variable assignments
student_name = "Pramooth"      # str (text)
year_of_study = 2              # int (whole number)
cgpa = 8.4                     # float (decimal number)
is_learning_python = True      # bool (True or False)

print("=== Student Profile ===")
print("Name            :", student_name, "| Type:", type(student_name))
print("Year of Study   :", year_of_study, "| Type:", type(year_of_study))
print("Sample CGPA     :", cgpa, "| Type:", type(cgpa))
print("Learning Python :", is_learning_python, "| Type:", type(is_learning_python))

# Using f-strings for clean output
print("\n=== Formatted Summary ===")
print(f"{student_name} is a Year {year_of_study} AI & Data Science student.")

# Variables can be updated with new values
completed_days = 2
completed_days = completed_days + 1
print(f"Currently studying Day {completed_days} of Week 1 Foundations.")
