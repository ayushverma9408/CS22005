# Lab 2 — Python Collections and Student Data Management

This teaching group contains Questions 3 and 4 from the compiled experiment sheet.

## Programs

| Question | File | Main concepts |
|---|---|---|
| 3 | `3-student-record-management.py` | Lists, dictionaries, insertion, deletion, search |
| 4 | `4-course-enrolment-sets.py` | Tuples, sets, union, intersection, difference |

## How to run

```bash
python "Lab 2/3-student-record-management.py"
python "Lab 2/4-course-enrolment-sets.py"
```

## Concepts to understand

- A **list** is ordered and mutable; the record manager stores multiple student dictionaries in a list.
- A **dictionary** stores a record as key-value pairs.
- A **tuple** is ordered and immutable; it stores each student's roll number and name.
- A **set** stores unique values.
- **Union** gives all distinct courses; **intersection** gives courses common to sets; **difference** gives courses present in one set but absent from the others.

## Complexity notes

Let n be the number of student records and c the total number of course entries.
- Insertion at the end of a Python list is amortized O(1).
- Search and deletion scan the list and take O(n) time.
- Set construction and common set operations are expected to take time proportional to the number of elements involved.

## Important edge cases

- The student-record program stores data in memory only; records disappear when the program exits.
- Roll numbers are stored as strings so leading zeroes are preserved.
- The course-enrolment program handles zero students without attempting an intersection.
- Set output order is not guaranteed.

## Viva preparation

1. Differentiate list, tuple, set and dictionary.
2. Why is a tuple suitable for storing fixed student details?
3. What is the difference between union and intersection?
4. What does set difference return?
5. What is the time complexity of searching a list?
