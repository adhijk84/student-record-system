import streamlit as st

# Store students in session state
if "students" not in st.session_state:
    st.session_state.students = []

students = st.session_state.students


# Grade calculation
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


st.title("🎓 Student Record Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Search Student", "Class Statistics"]
)

# ADD STUDENT
if menu == "Add Student":

    st.header("Add New Student")

    name = st.text_input("Student Name")
    roll = st.text_input("Roll Number")

    marks = []
    for i in range(1, 6):
        mark = st.number_input(f"Subject {i} Marks", 0, 100)
        marks.append(mark)

    if st.button("Add Student"):

        for s in students:
            if s["roll"] == roll:
                st.error("Roll number already exists!")
                break
        else:
            total = sum(marks)
            avg = total / 5
            grade = calculate_grade(avg)

            student = {
                "name": name,
                "roll": roll,
                "marks": marks,
                "total": total,
                "average": avg,
                "grade": grade
            }

            students.append(student)
            st.success("Student added successfully!")


# VIEW STUDENTS
elif menu == "View Students":

    st.header("All Students")

    if not students:
        st.warning("No students found")
    else:
        for s in students:
            st.write("----")
            st.write("Name:", s["name"])
            st.write("Roll:", s["roll"])
            st.write("Marks:", s["marks"])
            st.write("Total:", s["total"])
            st.write("Average:", round(s["average"], 2))
            st.write("Grade:", s["grade"])


# SEARCH STUDENT
elif menu == "Search Student":

    st.header("Search Student")

    roll = st.text_input("Enter Roll Number")

    if st.button("Search"):

        for s in students:
            if s["roll"] == roll:
                st.success("Student Found")
                st.write(s)
                break
        else:
            st.error("Student not found")


# CLASS STATISTICS
elif menu == "Class Statistics":

    st.header("Class Statistics")

    if not students:
        st.warning("No student data available")
    else:
        total_students = len(students)
        class_avg = sum(s["average"] for s in students) / total_students

        highest = max(students, key=lambda x: x["total"])
        lowest = min(students, key=lambda x: x["total"])

        st.write("Total Students:", total_students)
        st.write("Class Average:", round(class_avg, 2))
        st.write("Highest Scorer:", highest["name"], "-", highest["total"])
        st.write("Lowest Scorer:", lowest["name"], "-", lowest["total"])