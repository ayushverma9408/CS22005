'''
Question 3: Manage student records using a list of dictionaries.
Supports insertion, deletion, search and display.
'''

students = []


def insert_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    branch = input("Enter Branch: ")

    student = {
        "Roll No": roll,
        "Name": name,
        "Age": age,
        "Branch": branch
    }

    students.append(student)
    print("Student record inserted successfully.")


def delete_student():
    roll = input("Enter Roll No to delete: ")

    for student in students:
        if student["Roll No"] == roll:
            students.remove(student)
            print("Student record deleted.")
            return

    print("Student not found.")


def search_student():
    roll = input("Enter Roll No to search: ")

    for student in students:
        if student["Roll No"] == roll:
            print("\nStudent Found")
            print(student)
            return

    print("Student not found.")


def display_students():
    if not students:
        print("No student records available.")
        return

    print("\nStudent Records:")
    for student in students:
        print(student)


while True:
    print("\n----- Student Record Management -----")
    print("1. Insert Student")
    print("2. Delete Student")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        insert_student()
    elif choice == "2":
        delete_student()
    elif choice == "3":
        search_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("Program Ended.")
        break
    else:
        print("Invalid choice! Enter a number from 1 to 5.")
