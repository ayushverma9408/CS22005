from contextlib import closing
from pathlib import Path
import sqlite3


# Keep the database beside this Python file, regardless of the terminal's folder.
DB_FILE = Path(__file__).with_name("student.db")


def read_student():
    """Read and validate one student's details."""
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ").strip()
    dept = input("Enter department: ").strip()
    cgpa = float(input("Enter CGPA (0 to 10): "))

    if roll <= 0:
        raise ValueError("Roll number must be positive.")
    if not name or not dept:
        raise ValueError("Name and department cannot be empty.")
    if not 0 <= cgpa <= 10:
        raise ValueError("CGPA must be between 0 and 10.")

    return roll, name, dept, cgpa


def main():
    # The connection context commits/rolls back; closing() also closes the file.
    with closing(sqlite3.connect(DB_FILE)) as con, con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                dept TEXT NOT NULL,
                cgpa REAL NOT NULL CHECK(cgpa BETWEEN 0 AND 10)
            )
        """)

        try:
            n = int(input("How many student records do you want to insert? "))
            if n < 0:
                raise ValueError("Number of records cannot be negative.")

            for i in range(n):
                print(f"\nStudent {i + 1}")
                try:
                    student = read_student()
                    con.execute(
                        "INSERT INTO students (roll, name, dept, cgpa) VALUES (?, ?, ?, ?)",
                        student
                    )
                    print("Student record inserted.")
                except ValueError as e:
                    print("Invalid input:", e)
                except sqlite3.IntegrityError:
                    print("That roll number already exists. Record skipped.")

        except ValueError as e:
            print("Invalid input:", e)

        rows = con.execute(
            "SELECT roll, name, dept, cgpa FROM students ORDER BY roll"
        ).fetchall()

        print("\nStudent Records")
        print("-" * 55)
        if rows:
            for row in rows:
                print(f"Roll: {row[0]} | Name: {row[1]} | Department: {row[2]} | CGPA: {row[3]:.2f}")
        else:
            print("No student records found.")


if __name__ == "__main__":
    main()
