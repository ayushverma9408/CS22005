from contextlib import closing
from pathlib import Path
import sqlite3


DB_FILE = Path(__file__).with_name("employee.db")


def create_table(con):
    con.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            eid INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            designation TEXT NOT NULL,
            dept TEXT NOT NULL,
            salary REAL NOT NULL CHECK(salary >= 0)
        )
    """)


def display_employees(con):
    rows = con.execute("""
        SELECT eid, name, designation, dept, salary
        FROM employees
        ORDER BY eid
    """).fetchall()

    if not rows:
        print("No employee records found.")
        return

    print("\nEmployee Records")
    print("-" * 75)
    for row in rows:
        print(
            f"ID: {row[0]} | Name: {row[1]} | Designation: {row[2]} | "
            f"Department: {row[3]} | Salary: {row[4]:.2f}"
        )


def insert_employee(con):
    eid = int(input("Employee ID: "))
    name = input("Name: ").strip()
    designation = input("Designation: ").strip()
    dept = input("Department: ").strip()
    salary = float(input("Salary: "))

    if eid <= 0:
        raise ValueError("Employee ID must be positive.")
    if not name or not designation or not dept:
        raise ValueError("Name, designation and department cannot be empty.")
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    con.execute(
        """INSERT INTO employees (eid, name, designation, dept, salary)
           VALUES (?, ?, ?, ?, ?)""",
        (eid, name, designation, dept, salary)
    )
    print("Employee inserted successfully.")


def update_salary(con):
    eid = int(input("Enter employee ID to update: "))
    salary = float(input("Enter new salary: "))

    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    cur = con.execute(
        "UPDATE employees SET salary = ? WHERE eid = ?",
        (salary, eid)
    )
    print("Salary updated." if cur.rowcount else "Employee ID not found.")


def delete_employee(con):
    eid = int(input("Enter employee ID to delete: "))
    cur = con.execute("DELETE FROM employees WHERE eid = ?", (eid,))
    print("Employee deleted." if cur.rowcount else "Employee ID not found.")


def main():
    # Entering the connection context manages the transaction; closing() closes it.
    with closing(sqlite3.connect(DB_FILE)) as con, con:
        create_table(con)

        while True:
            print("\nEMPLOYEE DATABASE")
            print("1. Insert employee")
            print("2. Display employees")
            print("3. Update employee salary")
            print("4. Delete employee")
            print("5. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    insert_employee(con)
                elif choice == 2:
                    display_employees(con)
                elif choice == 3:
                    update_salary(con)
                elif choice == 4:
                    delete_employee(con)
                elif choice == 5:
                    print("Exiting employee database.")
                    break
                else:
                    print("Please choose a number from 1 to 5.")

            except ValueError as e:
                print("Invalid input:", e)
            except sqlite3.IntegrityError:
                print("Could not insert: this employee ID may already exist.")
            except sqlite3.Error as e:
                print("Database error:", e)


if __name__ == "__main__":
    main()
