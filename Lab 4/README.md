# Lab 4 — Inheritance and NumPy Student Marks Analysis

This teaching group contains Questions 7 and 8 from the compiled experiment sheet.

## Programs

| Question | File | Main concepts |
|---|---|---|
| 7 | `1-library.py` | Classes, inheritance, polymorphism, issue/return operations |
| 8 | `8-student-marks.py` | NumPy arrays, totals, averages, percentage improvement, vectorization |

## Question 8 data

The program uses the mid-semester and end-semester marks for five students across Mathematics, Physics, Chemistry and English, as printed on page 1 of the compiled experiment sheet.

For each student it calculates total and average marks in both examinations, then calculates percentage improvement:

```text
((End-semester total - Mid-semester total) / Mid-semester total) * 100
```

It also calculates the average percentage improvement for each subject across the class.

## Dependency

```bash
python -m pip install numpy
```

## How to run

```bash
python "Lab 4/1-library.py"
python "Lab 4/8-student-marks.py"
```

## Concepts to understand

- A **class** defines attributes and methods shared by objects.
- **Inheritance** allows Book, Magazine and Journal to reuse the LibraryItem class.
- **Polymorphism** allows related objects to respond to the same method call in their own way.
- NumPy arrays support vectorized operations.
- `axis=1` calculates a result across each student's row of subject marks.

## Viva preparation

1. What is the difference between a class and an object?
2. Explain inheritance and polymorphism.
3. What is method overriding?
4. What is vectorization in NumPy?
5. What does `axis=1` mean in `np.sum()`?
6. How is percentage improvement calculated?
