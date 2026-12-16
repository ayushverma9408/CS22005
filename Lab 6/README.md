# Lab 6 — Matrix Operations and Eigenvalues

This lab uses NumPy to perform matrix calculations.

## Programs

| File | Question / task | Main concepts |
|---|---|---|
| `det_inv_adj.py` | Calculate determinant, inverse and adjoint of a square matrix | Determinants, matrix inverse, adjugate |
| `eigen_val_vec.py` | Calculate eigenvalues and eigenvectors | Characteristic equation, eigenpairs |

## Dependency

```bash
python -m pip install numpy
```

## How to run

```bash
python "Lab 6/det_inv_adj.py"
python "Lab 6/eigen_val_vec.py"
```

## Concepts to understand

- A determinant is defined for square matrices.
- A matrix is invertible only when its determinant is non-zero.
- The adjugate is the transpose of the cofactor matrix.
- An eigenvalue λ and non-zero eigenvector (v) satisfy (Av = \lambda v).

## Complexity notes

For an (n \times n) dense matrix, standard numerical determinant, inverse and eigenvalue routines generally require (O(n^3)) time.

## Important edge cases

- The input must describe a square matrix.
- A singular matrix has no ordinary inverse.
- Floating-point results may contain small rounding errors.
- Eigenvectors are not unique in scale: any non-zero scalar multiple is also an eigenvector.

## Viva preparation

1. What is a square matrix?
2. When does a matrix have an inverse?
3. Define the adjugate of a matrix.
4. What is the characteristic equation?
5. Verify the eigenvector relation (Av = \lambda v).
