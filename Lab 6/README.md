# Lab 6 — Matrix Properties and Eigenvalues

This teaching group contains Questions 11 and 12 from the compiled experiment sheet.

## Programs

| Question | File | Main concepts |
|---|---|---|
| 11 | `11-matrix-properties.py` | Determinant, inverse and rank |
| 12 | `12-eigenvalues-eigenvectors.py` | Eigenvalues and eigenvectors |

## Dependency

```bash
python -m pip install numpy
```

## How to run

```bash
python "Lab 6/11-matrix-properties.py"
python "Lab 6/12-eigenvalues-eigenvectors.py"
```

## Concepts to understand

- A determinant is defined for square matrices.
- A matrix is invertible only when its determinant is non-zero.
- The **rank** is the number of linearly independent rows or columns.
- An eigenvalue λ and non-zero eigenvector v satisfy Av = λv.

## Important edge cases

- Enter a square matrix for all these operations.
- A singular matrix has no ordinary inverse.
- Floating-point results may contain small rounding errors.
- Eigenvectors are not unique in scale: any non-zero scalar multiple is also an eigenvector.

## Viva preparation

1. What is a determinant?
2. When does a matrix have an inverse?
3. What is the rank of a matrix?
4. What is the characteristic equation?
5. Verify the eigenvector relation Av = λv.
