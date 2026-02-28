# Student Record Management System

students = []

# Function to calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 75:
        return 'B'
    elif avg >= 60:
        return 'C'
    elif avg >= 50:
        return 'D'
    else:
        return 'F'

# Function to add student
def add_student():
    roll = input("Enter Roll Number: ")

    for s in students:
        if s['roll'] == roll:
            print("❌ Roll Number already exists!")
            return

    name = input("Enter Student Name: ")
    marks = []

    for i in range(1, 6):
        m = float(input(f"Enter marks for subject {i}: "))
        marks.append(m)

    total = sum(marks)
    avg = total / 5
    grade = calculate_grade(avg)

    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "average": avg,
        "grade": grade
    }

    students.append(student)
    print("✅ Student added successfully!")

# Function to view students
def view_students():
    if not students:
        print("⚠ No students found!")
        return

    for s in students:
        print("-" * 40)
        print(f"Roll     : {s['roll']}")
        print(f"Name     : {s['name']}")
        print(f"Marks    : {s['marks']}")
        print(f"Total    : {s['total']}")
        print(f"Average  : {s['average']:.2f}")
        print(f"Grade    : {s['grade']}")

# Function to search student
def search_student():
    roll = input("Enter Roll Number to search: ")
    for s in students:
        if s['roll'] == roll:
            print("🎯 Student Found")
            print(s)
            return
    print("❌ Student not found!")

# Function for statistics
def class_statistics():
    if not students:
        print("⚠ No students available!")
        return

    total_students = len(students)
    class_avg = sum(s['average'] for s in students) / total_students

    highest = max(students, key=lambda x: x['total'])
    lowest = min(students, key=lambda x: x['total'])

    print("\n📊 Class Statistics")
    print("Total Students:", total_students)
    print("Class Average :", round(class_avg, 2))
    print("Highest Scorer:", highest['name'], "-", highest['total'])
    print("Lowest Scorer :", lowest['name'], "-", lowest['total'])

# Main menu loop
while True:
    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Class Statistics")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        class_statistics()
    elif choice == '5':
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again!")