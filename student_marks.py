# Week 1 - Python Basics: Student Marks Calculator

marks = []

for subject in range(1, 6):
    mark = float(input(f"Enter marks for subject {subject} (0-100): "))
    if mark < 0 or mark > 100:
        print("Invalid mark. Please enter a value from 0 to 100.")
        raise SystemExit
    marks.append(mark)

total = sum(marks)
percentage = total / 5

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("\n----- Student Mark Report -----")
print("Total Marks:", total, "/ 500")
print(f"Percentage: {percentage:.2f}%")
print("Grade:", grade)
