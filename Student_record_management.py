import json

students = []

# Load students from file
def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except:
        students = []

# Save students to file
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

# Add student (with unique roll)
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    for student in students:
        if student["Roll"] == roll:
            print("Roll number already exists!")

            choice = input("Do you want to update this student? (yes/no): ")

            if choice.lower() == "yes":
                # update existing student
                student["Name"] = name
                student["Marks"] = marks
                save_students()
                print("Student updated successfully!")
                return
            else:
                print("Operation cancelled.")
                return

    # if roll not found → add new
    student = {
        "Name": name,
        "Roll": roll,
        "Marks": marks
    }

    students.append(student)
    save_students()
    print("Student added successfully!")

# View students
def view_students():
    if not students:
        print("No student records found.")
    else:
        print("\nStudent Records:")
        for student in students:
            print(student)

# Search student
def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student.get("Roll") == roll:
            print("Student Found:", student)
            return

    print("Student not found.")

# Delete student
def delete_student():
    roll = input("Enter roll number to delete: ")

    for student in students:
        if student.get("Roll") == roll:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found.")

# Update student
def update_student():
    roll = input("Enter roll number to update: ")

    for student in students:
        if student.get("Roll") == roll:
            print("Student Found:", student)

            new_name = input("Enter new name (leave blank to keep same): ")
            new_roll = input("Enter new roll (leave blank to keep same): ")
            new_marks = input("Enter new marks (leave blank to keep same): ")

            #check duplicate roll if changed
            if new_roll:
                for s in students:
                    if s["Roll"] == new_roll and s != student:
                        print("Roll number already exists!")
                        return
                student["Roll"] = new_roll

            if new_name:
                student["Name"] = new_name
            if new_marks:
                student["Marks"] = new_marks

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")

# Main menu
def menu():
    load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Update Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            update_student()
        elif choice == "6":
            print(" Exiting program...")
            break
        else:
            print("Invalid choice")

menu()