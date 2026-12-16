"""
Q3: Manage student records using a list of dictionaries.
Records are stored in memory while the program is running.
"""

students = []


def insert_student():
    roll = input("Enter Roll No: ").strip()

    if any(student["Roll No"] == roll for student in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Age must be a whole number.")
        return

    if age <= 0:
        print("Age must be positive.")
        return

    branch = input("Enter Branch: ").strip()
    student = {
        "Roll No": roll,
        "Name": name,
        "Age": age,
        "Branch": branch
    }
    students.append(student)
    print("Student record inserted successfully.")


def delete_student():
    roll = input("Enter Roll No to delete: ").strip()

    for i, student in enumerate(students):
        if student["Roll No"] == roll:
            del students[i]
            print("Student record deleted.")
            return

    print("Student not found.")


def search_student():
    roll = input("Enter Roll No to search: ").strip()

    for student in students:
        if student["Roll No"] == roll:
            print("\nStudent Found")
            for key, value in student.items():
                print(f"{key}: {value}")
            return

    print("Student not found.")


def display_students():
    if not students:
        print("No student records available.")
        return

    print("\nStudent Records:")
    for student in students:
        print("-" * 30)
        for key, value in student.items():
            print(f"{key}: {value}")


def main():
    while True:
        print("\n----- Student Record Management -----")
        print("1. Insert Student")
        print("2. Delete Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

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


if __name__ == "__main__":
    main()
