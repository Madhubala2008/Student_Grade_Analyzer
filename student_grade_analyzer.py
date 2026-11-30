
# Student Grade Analyzer Using Python

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student():
    name = input("Enter student name: ")

    subjects = ["Python", "Maths", "English", "Computer Science", "Science"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks in {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Please enter marks between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    status = "PASS" if all(mark >= 35 for mark in marks.values()) else "FAIL"
    print("\n========== STUDENT REPORT ==========")
    print("Student Name:", name)

    for subject, mark in marks.items():
        print(f"{subject}: {mark}")

    print("-----------------------------------")
    print("Total Marks:", total, "/ 500")
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", status)
    print("===================================")


analyze_student()
