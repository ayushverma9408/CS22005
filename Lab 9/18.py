from contextlib import closing
from pathlib import Path
import sqlite3


DB_FILE = Path(__file__).with_name("employee.db")

# Demonstration records are inserted only when the employee table is empty.
SAMPLE_EMPLOYEES = [
    (101, "Aman", "Developer", "CSE", 50000),
    (102, "Riya", "Analyst", "CSE", 60000),
    (103, "Raj", "Engineer", "ECE", 45000),
    (104, "Neha", "Manager", "ECE", 70000)
]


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


def add_sample_data_if_empty(con):
    count = con.execute("SELECT COUNT(*) FROM employees").fetchone()[0]

    if count == 0:
        con.executemany(
            """INSERT INTO employees (eid, name, designation, dept, salary)
               VALUES (?, ?, ?, ?, ?)""",
            SAMPLE_EMPLOYEES
        )
        print("Added the sample employee records for demonstration.")


def main():
    with closing(sqlite3.connect(DB_FILE)) as con, con:
        create_table(con)
        add_sample_data_if_empty(con)

        dept = input("Enter department to prepare salary report: ").strip()
        if not dept:
            print("Department cannot be empty.")
            return

        rows = con.execute("""
            SELECT eid, name, designation, salary
            FROM employees
            WHERE UPPER(dept) = UPPER(?)
            ORDER BY eid
        """, (dept,)).fetchall()

        print(f"\nSalary Report — {dept.upper()}")
        print("-" * 65)

        if not rows:
            print("No employees found in this department.")
            return

        for eid, name, designation, salary in rows:
            print(
                f"ID: {eid} | Name: {name} | "
                f"Designation: {designation} | Salary: {salary:.2f}"
            )

        summary = con.execute("""
            SELECT COUNT(*), COALESCE(SUM(salary), 0), COALESCE(AVG(salary), 0)
            FROM employees
            WHERE UPPER(dept) = UPPER(?)
        """, (dept,)).fetchone()

        print("\nSummary")
        print("Number of employees:", summary[0])
        print(f"Total salary: {summary[1]:.2f}")
        print(f"Average salary: {summary[2]:.2f}")


if __name__ == "__main__":
    main()
