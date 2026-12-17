# Lab 2 — Python Collections and Student Data Management (Q3–Q4)

This guide starts with the basics. You do not need to know lists, tuples, dictionaries or sets before reading it.

## What you will learn

- How Python stores many values in one variable.
- The difference between lists, tuples, dictionaries and sets.
- How to build a menu-driven program.
- How to add, find, display and delete records.
- How set operations compare course enrolments.

## Visual learning map

**Q3 — Student register:** the outer list stores many student records; each record is a dictionary of labelled fields.

```mermaid
flowchart TD
    A[Student records list] --> B[Student dictionary 1]
    A --> C[Student dictionary 2]
    A --> D[Student dictionary 3]
    B --> E[Roll number]
    B --> F[Name]
    B --> G[Age]
    B --> H[Branch]
```

**Q4 — Set operations:** compare the course collections of two students.

```mermaid
flowchart LR
    A[Student A courses] --> U[Union: A or B]
    B[Student B courses] --> U
    A --> I[Intersection: common courses]
    B --> I
    A --> DA[Difference: A minus B]
    B --> DB[Difference: B minus A]
```


---

## Q3 — Student record management using a list of dictionaries

### 1. Understand the problem

Imagine keeping a small register of students. Each student has a roll number, name, age and branch. The program must let the user insert, search, delete and display records.

A **record** means a group of related details belonging to one person.

### 2. The four basic Python data structures

**List:** An ordered collection that can grow or shrink. Example: [10, 20, 30]. Lists are written using square brackets.

**Dictionary:** Stores information as key-value pairs. Example: {"Name": "Riya", "Age": 19}. The key "Name" helps us find its value "Riya".

**Tuple:** An ordered collection that cannot be changed after creation. Example: ("24CS001", "Riya"). Tuples use parentheses.

**Set:** An unordered collection that keeps only unique values. Example: {"Python", "DBMS"}.

Q3 uses a list to hold many dictionaries. Each dictionary represents one student:

~~~python
student = {
    "Roll No": "24CS001",
    "Name": "Riya",
    "Age": 19,
    "Branch": "CSE"
}
students = [student]
~~~

Think of the list as the whole register and each dictionary as one row in that register.

### 3. Important syntax

| Code | Meaning |
|---|---|
| students = [] | Start with an empty list. |
| students.append(student) | Add one dictionary to the end of the list. |
| student["Name"] | Read the value stored under the Name key. |
| for student in students | Visit every record one by one. |
| any(condition for item in list) | Check whether at least one item satisfies a condition. |
| enumerate(students) | Get both each item's position and its value. |
| del students[i] | Delete the item at position i. |
| break | Exit the menu loop. |
| return | End the current function. |

### 4. How the menu works

1. The program starts with an empty list.
2. It repeatedly displays a menu.
3. The user's choice decides which function runs.
4. Insert creates a dictionary and appends it to the list.
5. Search scans records until the roll number matches.
6. Delete finds the matching position and removes that record.
7. Display prints every saved record.
8. Exit uses break to stop the loop.

### 5. Sample interaction

~~~text
----- Student Record Management -----
1. Insert Student
2. Delete Student
3. Search Student
4. Display All Students
5. Exit
Enter your choice: 1
Enter Roll No: 24CS001
Enter Name: Riya
Enter Age: 19
Enter Branch: CSE
Student record inserted successfully.
~~~

Choose 4 to display the record. Choose 3 and enter 24CS001 to search for it.

### 6. Important design notes and complexity

- The records exist only while the program is running. Closing it clears the list; this is not permanent file/database storage.
- Duplicate roll numbers are rejected so that one roll number identifies one record.
- Invalid ages and empty names are rejected.
- Insert at the end of a list is amortized **O(1)**.
- Search, duplicate checking and deletion take **O(n)** time for n students because the program may inspect every record.

---

## Q4 — Course enrolment using tuples and sets

### 1. Understand the problem

Suppose several students choose courses. We want to answer questions such as:

- Which courses have been selected by anyone?
- Which courses are common to every student?
- Which courses are unique to one student?

This is exactly what **set operations** help us calculate.

### 2. Store student identity in a tuple

A tuple such as ("24CS001", "Riya") stores the roll number and name together. It is suitable here because these two identity values are treated as a fixed pair.

### 3. Understand set operations visually

Let:

- Student A courses = {Python, Maths, DBMS}
- Student B courses = {Python, AI, DBMS}

**Union (A | B):** Everything selected by either student.

Result: {Python, Maths, DBMS, AI}

**Intersection (A & B):** Only courses selected by both students.

Result: {Python, DBMS}

**Difference (A - B):** Courses selected by A but not B.

Result: {Maths}

The difference is directional: A - B may not equal B - A.

### 4. Python syntax

| Code | Meaning |
|---|---|
| courses = set() | Create an empty set. |
| courses.add(course) | Add one course; duplicates are automatically ignored. |
| a.union(b) | Return all distinct elements from both sets. |
| a.intersection(b) | Return elements present in both sets. |
| a - b | Return elements in a but not b. |
| other.update(courses) | Add all elements from courses into other. |
| sorted(my_set) | Return a sorted list for predictable display. |

### 5. Dry run

A = {Python, Maths, DBMS}
B = {Python, AI, DBMS}

- Union = {Python, Maths, DBMS, AI}
- Intersection = {Python, DBMS}
- A - B = {Maths}
- B - A = {AI}

For more than two students, the program's common-course calculation finds the intersection across all students, while the pairwise section compares each pair separately.

### 6. Important edge cases

- If there are zero students, the program does not attempt an intersection.
- If a student enters the same course twice, the set stores it once.
- Set order is not fixed, so the program sorts courses before displaying them.
- Course names are case-sensitive: "Python" and "python" are different strings.

### 7. Complexity

Let c be the total number of course entries. Building sets and performing union/intersection/difference operations are expected to take time proportional to the number of elements processed. Searching a list of student tuples is linear in the number of students.

---

## Viva preparation — with answers

1. **What is a list?** An ordered, mutable collection of items.
2. **What is a dictionary?** A collection of key-value pairs.
3. **What is a tuple?** An ordered collection that cannot be modified after creation.
4. **What is a set?** A collection of unique elements; duplicate values are removed.
5. **Can a list contain dictionaries?** Yes. Each dictionary can represent one record.
6. **What does append() do?** Adds an item to the end of a list.
7. **How do you access a dictionary value?** Use its key, for example student["Name"].
8. **What is union?** All distinct elements that occur in either set.
9. **What is intersection?** Elements common to all sets being compared.
10. **What is set difference?** Elements in the first set that are not in the second.
11. **Is A - B always equal to B - A?** No. Difference is directional.
12. **Why can set output order change?** Sets are unordered collections.
13. **What is a menu-driven program?** A program that repeatedly offers choices and performs an action based on the selected option.
14. **Are Q3 records saved after exit?** No. They are stored only in memory.

## How to run

From the repository root:

~~~bash
python "Lab 2/3-student-record-management.py"
python "Lab 2/4-course-enrolment-sets.py"
~~~

Both programs use only the Python standard library.
