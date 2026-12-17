# Lab 9 — SQLite Database Programming

This lab contains Questions 16–18. It teaches how a Python program stores information permanently in a relational database and retrieves or modifies it using SQL.

## Program index

| Question | File | Purpose |
|---|---|---|
| 16 | [16.py](16.py) | Insert student records and display the stored records |
| 17 | [17.py](17.py) | Employee database menu: insert, display, update and delete |
| 18 | [18.py](18.py) | Display employees and calculate salary statistics for a department |

## Setup and execution

SQLite is included with Python through the standard-library `sqlite3` module. No separate database server or package installation is required.

Run these commands from the repository root:

```bash
python "Lab 9/16.py"
python "Lab 9/17.py"
python "Lab 9/18.py"
```

The database files are created beside the Python scripts:

- `student.db` is used by Q16.
- `employee.db` is shared by Q17 and Q18.

**Important:** SQLite data remains saved after the program exits. Running a program again does not automatically clear the database. Q16 may report a duplicate roll number; Q17 will preserve earlier employee changes. Q18 inserts its four demonstration records only if the employee table is empty.

## Visual learning map

**Database structure:** each table stores records in rows. Primary keys identify rows uniquely.

```mermaid
erDiagram
    STUDENTS {
        int roll PK
        string name
        string dept
        float cgpa
    }
    EMPLOYEES {
        int eid PK
        string name
        string dept
        float salary
    }
```

**Q17 — CRUD operations:** all four actions operate on the employee table.

```mermaid
flowchart LR
    A[User choice] --> B[Create: INSERT]
    A --> C[Read: SELECT]
    A --> D[Update: UPDATE]
    A --> E[Delete: DELETE]
    B --> F[(Employee table)]
    C --> F
    D --> F
    E --> F
```


## First understand the database vocabulary

- **Database:** an organised collection of information.
- **Table:** stores related records in rows and columns.
- **Row/record:** one complete entry, such as one student.
- **Column/field:** one property, such as name or CGPA.
- **Primary key:** a column (or group of columns) that uniquely identifies each row.
- **Connection:** the link between Python and the database.
- **Cursor:** an object used to execute SQL and retrieve query results.

Python's `sqlite3.connect()` opens an existing database or creates it if it does not exist. `CREATE TABLE IF NOT EXISTS` creates the table only when needed.

## Q16 — Student record insertion and display

The `students` table has four columns:

| Column | SQL type | Meaning |
|---|---|---|
| `roll` | INTEGER PRIMARY KEY | Unique student roll number |
| `name` | TEXT | Student name |
| `dept` | TEXT | Department |
| `cgpa` | REAL | CGPA from 0 to 10 |

### Logic step by step

1. Build the database path relative to the Python file.
2. Connect to `student.db`.
3. Create the table if it does not exist.
4. Ask how many records should be inserted.
5. Read and validate each student's details.
6. Execute an `INSERT` statement with placeholders.
7. Select all records and display them in roll-number order.

Example SQL:

```sql
INSERT INTO students (roll, name, dept, cgpa)
VALUES (?, ?, ?, ?);
```

The question marks are placeholders. The values are supplied separately as a tuple. This is safer and more reliable than joining user input into an SQL string.

### Example run

```text
How many student records do you want to insert? 2

Student 1
Enter roll number: 11
Enter name: Anu
Enter department: CSE
Enter CGPA (0 to 10): 8.4
Student record inserted.

Student 2
Enter roll number: 12
Enter name: Ravi
Enter department: ECE
Enter CGPA (0 to 10): 7.9
Student record inserted.
```

The final display contains the two saved records. Exact output also depends on records inserted in earlier runs.

## Q17 — Employee CRUD operations

CRUD stands for the four basic database operations:

| Operation | SQL command | Meaning |
|---|---|---|
| Create | INSERT | Add a new employee |
| Read | SELECT | Display stored employees |
| Update | UPDATE | Change an employee's salary |
| Delete | DELETE | Remove an employee |

The `employees` table uses `eid` as its primary key. The menu repeats until the user chooses Exit.

### Important SQL statements

```sql
-- Insert a row
INSERT INTO employees VALUES (?, ?, ?, ?, ?);

-- Display rows
SELECT * FROM employees;

-- Update one employee's salary
UPDATE employees SET salary = ? WHERE eid = ?;

-- Delete one employee
DELETE FROM employees WHERE eid = ?;
```

The `WHERE` condition matters. Without it, an UPDATE or DELETE could affect every row in the table. The program checks `rowcount` to report whether the requested employee ID existed.

### Suggested practice

Insert employee 201, display the table, change that employee's salary, display again, delete employee 201, and display once more. This sequence demonstrates all four CRUD operations.

## Q18 — Department-wise salary report

Q18 uses the same `employee.db` file as Q17. It asks for a department, lists matching employees, and calculates:

- Employee count using `COUNT(*)`.
- Total salary using `SUM(salary)`.
- Average salary using `AVG(salary)`.

The query uses a parameter for the department name. The comparison is case-insensitive, so entering `cse` or `CSE` finds the same department.

Example with the built-in demonstration records:

```text
Enter department to prepare salary report: CSE

Salary Report — CSE
ID: 101 | Name: Aman | Designation: Developer | Salary: 50000.00
ID: 102 | Name: Riya | Designation: Analyst | Salary: 60000.00

Number of employees: 2
Total salary: 110000.00
Average salary: 55000.00
```

If Q17 has already populated `employee.db`, Q18 reports those existing records instead of inserting the demonstration records.

## Transactions and saving data

A database connection context (`with sqlite3.connect(...)`) commits successful changes when the block finishes and rolls back the transaction if an exception escapes the block. The program uses this to keep database changes consistent. See the [official Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html) for connection, SQL parameter binding and transaction details.

## Common mistakes

- Forgetting that a primary key must be unique.
- Writing SQL values directly into a query string instead of using placeholders.
- Forgetting the `WHERE` clause in UPDATE or DELETE.
- Expecting database records to disappear when the Python program closes.
- Running Q18 after Q17 and wondering why the demonstration data was not inserted: Q18 seeds sample data only when the table is empty.
- Entering negative salary or CGPA outside the accepted range.

## Complexity

For a table with (n) records, displaying all records or searching without a useful index can require (O(n)) work. A primary-key lookup is typically much faster with its index. Aggregate reports may scan all matching rows.

## Viva preparation — questions with answers

1. **What is SQLite?** A lightweight relational database engine that stores data in a local database file.
2. **What does `connect()` do?** Opens or creates the database and returns a connection object.
3. **What is a cursor?** An object used to execute SQL statements and fetch query results.
4. **What is a primary key?** A unique, non-null identifier for each row.
5. **What is the difference between `execute()` and `executemany()`?** `execute()` runs a statement with one set of parameters; `executemany()` applies a statement to multiple parameter sets.
6. **What does `fetchone()` return?** The next row, or `None` when no row remains.
7. **What does `fetchall()` return?** All remaining rows as a list.
8. **Why use placeholders?** They bind values separately from SQL text and help prevent SQL injection.
9. **What is CRUD?** Create, Read, Update and Delete.
10. **Why is WHERE important?** It limits which rows an UPDATE or DELETE statement affects.
11. **What does COMMIT do?** Saves the current transaction's changes.
12. **What is the purpose of COUNT, SUM and AVG?** They calculate count, total and average values.
13. **Why do Q17 and Q18 share a database file?** Both programs operate on the same employee table and can see each other's saved changes.
14. **What happens if a duplicate primary key is inserted?** SQLite rejects the insert with an integrity error.
