# Lab 5 — Statistical Analysis and Matrix Operations

This teaching group contains Questions 9 and 10 from the compiled experiment sheet.

## Programs

| Question | File | Main concepts |
|---|---|---|
| 9 (using NumPy) | `9-statistics-numpy.py` | `np.mean`, `np.median`, `np.std`, `np.min`, `np.max` |
| 9 (without NumPy) | `9-statistics-manual.py` | Loops, sorting, mean, median, population standard deviation |
| 10 (using NumPy) | `10-matrix-operations-numpy.py` | Array addition, subtraction, multiplication, transpose |
| 10 (without NumPy) | `10-matrix-operations-manual.py` | Nested lists and loops for matrix operations |

`examdata.py` is an empty file from the original repository. It is retained as an archival placeholder; it is not needed by the two experiments described in the compiled sheet.

## Question 9 datasets

Both statistics implementations use the exact marks, temperatures and sales lists supplied on page 1 of the compiled experiment sheet.

The standard deviation uses the population definition (division by n), matching NumPy's default `np.std()`.

## Question 10 operations

Both matrix programs perform:
- Addition and subtraction when the two matrices have the same dimensions.
- Matrix multiplication when columns in A equal rows in B.
- Transpose of both A and B.

The manual version uses Python nested lists and loops. The NumPy version uses array operations.

## Dependency

NumPy is needed only for the NumPy versions:

```bash
python -m pip install numpy
```

## How to run

```bash
python "Lab 5/9-statistics-numpy.py"
python "Lab 5/9-statistics-manual.py"
python "Lab 5/10-matrix-operations-numpy.py"
python "Lab 5/10-matrix-operations-manual.py"
```

## Complexity notes

For n values, mean, standard deviation, minimum and maximum take O(n) time; sorting-based median takes O(n log n). For matrices A of size r×k and B of size k×c, multiplication takes O(rkc) time.

## Viva preparation

1. Differentiate mean, median and standard deviation.
2. What is the difference between population and sample standard deviation?
3. What is the condition for matrix addition?
4. What is the condition for matrix multiplication?
5. What is a transpose?
6. What is the difference between NumPy arrays and nested Python lists?
