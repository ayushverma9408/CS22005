# Lab 9 — SQLite Database Programming

This lab contains Questions 16–18 and introduces relational database operations through Python's built-in `sqlite3` module.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `16.py` | Student database operations | SQLite connection, table creation, SQL queries |
| `17.py` | Employee database record operations | SQLite, insert/display/update/delete workflow |
| `18.py` | Department-wise salary report | SQL queries, filtering and aggregation |

## How to run

```bash
python "Lab 9/16.py"
python "Lab 9/17.py"
python "Lab 9/18.py"
```

The programs create or use local SQLite database files (for example, `student.db` and `employee.db`) in the current working directory. Run each program from the repository root unless the code's database path is changed.

## Concepts to understand

- `sqlite3.connect()` opens or creates a database.
- A cursor executes SQL statements.
- `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE` and `DELETE` are core SQL commands.
- `commit()` saves database changes.
- `fetchall()` retrieves all rows returned by a query.
- SQL aggregation can summarize records by department.

## Complexity notes

Database query performance depends on table size, indexes and query structure. A simple scan-based search may take (O(n)) time for (n) rows; indexes can improve lookup performance.

## Viva preparation

1. What is SQLite?
2. What is the role of a database cursor?
3. Differentiate `fetchone()` and `fetchall()`.
4. Why is `commit()` needed?
5. What is the purpose of SQL `GROUP BY`?
