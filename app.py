import streamlit as st

students = []

st.title("Student Record Management System")

menu = ["Add Student", "View Students", "Search Student", "Class Statistics"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Student":
    st.subheader("Add Student")

    name = st.text_input("Student Name")
    roll = st.text_input("Roll Number")

    marks = []
    for i in range(5):
        mark = st.number_input(f"Marks for Subject {i+1}", 0, 100)
        marks.append(mark)

    if st.button("Add Student"):
        student = {"name": name, "roll": roll, "marks": marks}
        students.append(student)
        st.success("Student Added Successfully!")

elif choice == "View Students":
    st.subheader("All Students")

    if students:
        st.write(students)
    else:
        st.info("No students added yet")

elif choice == "Search Student":
    st.subheader("Search Student")

    roll = st.text_input("Enter Roll Number")

    for student in students:
        if student["roll"] == roll:
            st.write(student)

elif choice == "Class Statistics":
    st.subheader("Class Statistics")

    total_students = len(students)
    st.write("Total Students:", total_students)