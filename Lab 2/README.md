# Lab 2 — Python Collections and Data Management

This lab uses tuples, sets, lists and dictionaries to store and process student information.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `q1-l2.py` | Analyse course enrolments and identify common and unique courses | Tuples, sets, union, intersection, difference |
| `q2-l2.py` | Manage student records with insert, delete, search and display operations | Lists, dictionaries, functions, menu-driven programs |

## How to run

```bash
python "Lab 2/q1-l2.py"
python "Lab 2/q2-l2.py"
```

## Concepts to understand

- **Tuple:** ordered and immutable; used here to store a student's roll number and name.
- **Set:** unordered collection of unique elements.
- **Union:** elements present in at least one set.
- **Intersection:** elements common to the sets.
- **Difference:** elements in one set but not in the other.
- **List:** ordered, mutable collection; used to hold student dictionaries.
- **Dictionary:** key-value mapping; used to represent each student's fields.

## Complexity notes

Let (n) be the number of students and (c) the total number of course entries.
- Building the enrolment sets takes expected (O(c)) time.
- Set union/intersection/difference are generally linear in the sizes of the involved sets.
- In the record manager, insertion is amortized (O(1)); search and deletion are (O(n)) because the list is scanned.

## Important edge cases

- In Question 1, the common-course calculation starts with the first student's set; entering zero students will therefore cause an error. Enter at least one student.
- Set display order is not guaranteed.
- The record manager stores records only while the program is running; it does not save them to a file.
- Roll numbers are treated as strings, which preserves leading zeroes.

## Viva preparation

1. What is the difference between a list and a tuple?
2. Can a set contain duplicate values?
3. Explain union, intersection and difference with an example.
4. Why is a dictionary useful for storing a student record?
5. What is the time complexity of searching a list?
