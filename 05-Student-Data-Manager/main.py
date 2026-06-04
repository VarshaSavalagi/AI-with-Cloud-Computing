students = {}

for i in range(5):
    name = input(f"Enter student {i+1} name: ")
    marks = float(input("Enter marks: "))

    students[name] = marks

average = sum(students.values()) / len(students)

topper = max(students, key=students.get)

print("\nClass Average:", round(average, 2))
print("Topper:", topper, "-", students[topper])


def grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 60:
        return "C"
    else:
        return "D"


print("\nGrades")

for student, marks in students.items():
    print(student, ":", grade(marks))