# Lab 4 — Object-Oriented Programming and NumPy

This lab combines an object-oriented library exercise with NumPy array operations.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `1-library.py` | Model books, magazines and journals; display, issue and return items | Classes, objects, inheritance, method overriding |
| `2-numpyA.py` | Matrix operations using NumPy | Arrays, matrix arithmetic |
| `2-numpyB.py` | Further matrix operations using NumPy | Array operations and numerical computation |

## How to run

Install NumPy once:

```bash
python -m pip install numpy
```

Run from the repository root:

```bash
python "Lab 4/1-library.py"
python "Lab 4/2-numpyA.py"
python "Lab 4/2-numpyB.py"
```

## Concepts to understand

- A **class** defines the attributes and methods shared by its objects.
- `__init__` initializes an object.
- **Inheritance** allows `Book`, `Magazine` and `Journal` to reuse `LibraryItem`.
- **Method overriding** lets a child class provide its own implementation of an inherited method.
- A NumPy array stores numerical data and supports vectorized operations.

## Complexity notes

- The library menu scans the list of items to find an ID, so lookup is (O(n)) for (n) items.
- Basic element-wise operations on an (r \times c) matrix take (O(rc)) time.

## Viva preparation

1. What is the difference between a class and an object?
2. What is the purpose of `self`?
3. Explain inheritance and method overriding.
4. What is the difference between a Python list and a NumPy array?
5. What is vectorization?
