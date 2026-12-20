# Lab 6 — Matrix Properties and Eigenvalues

This lab contains Questions 11 and 12.

## Program index

| Question | File | What it does |
|---|---|---|
| 11 | [11-matrix-properties.py](11-matrix-properties.py) | Finds determinant, rank, adjoint and inverse |
| 12 | [12-eigenvalues-eigenvectors.py](12-eigenvalues-eigenvectors.py) | Finds eigenvalues and eigenvectors |

## Setup and run

Install NumPy:

```bash
python -m pip install numpy
```

Run from the repository root:

```bash
python "Lab 6/11-matrix-properties.py"
python "Lab 6/12-eigenvalues-eigenvectors.py"
```

Enter a positive matrix size, then enter exactly that many numbers on each row.

## Visual learning map

**Q11 — Matrix properties:** the program reads a square matrix and computes its key properties.

```mermaid
flowchart TD
    A[Enter square matrix] --> B[Determinant]
    A --> C[Rank]
    A --> D[Adjoint]
    A --> E[Inverse]
    E --> F{Determinant non-zero?}
    F -->|Yes| G[Inverse exists]
    F -->|No| H[No inverse]
```

**Q12 — Eigenvalues and eigenvectors:** an eigenvector keeps its direction after multiplication by A; it is only scaled by its eigenvalue.

```mermaid
flowchart LR
    A[Matrix A] --> C[Find eigenvalue lambda]
    B[Non-zero vector v] --> D[Check A times v]
    C --> D
    D --> E[If A v = lambda v, v is an eigenvector]
```


## Q11 — Matrix properties

A matrix is a rectangular arrangement of numbers. These programs work with square matrices (same number of rows and columns).

- **Determinant:** a scalar value associated with a square matrix.
- **Rank:** number of linearly independent rows or columns.
- **Minor:** determinant left after deleting one row and one column.
- **Cofactor:** the minor multiplied by the sign $(-1)^{i+j}$.
- **Adjoint/adjugate:** transpose of the cofactor matrix.
- **Inverse:** matrix $A^{-1}$ satisfying $AA^{-1}=I$.

A matrix has an inverse exactly when it is non-singular (equivalently, its determinant is non-zero or its rank is full). The program checks rank before attempting the inverse. The adjugate is also calculated for singular matrices.

For a 2×2 example:

```text
A = [1  2]
    [3  4]
```

The determinant is $1\cdot4-2\cdot3=-2$, and the adjugate is:

```text
[ 4  -2]
[-3   1]
```

## Q12 — Eigenvalues and eigenvectors

An eigenvalue $\lambda$ and its non-zero eigenvector $v$ satisfy:

$$
Av=\lambda v
$$

The characteristic equation is:

$$
\det(A-\lambda I)=0
$$

NumPy's `np.linalg.eig(A)` returns the eigenvalues and eigenvectors. Eigenvectors are stored as **columns**: column $i$ corresponds to eigenvalue $i$. Their scale and sign are not unique.

The final check in the program verifies the equivalent matrix relation $AV=VD$, within floating-point tolerance.

## Dry run idea

For the diagonal matrix

$$
A=\begin{bmatrix}2&0\\0&3\end{bmatrix}
$$

The eigenvalues are 2 and 3. The corresponding eigenvectors point along the two coordinate axes. Substituting either pair into $Av=\lambda v$ verifies the definition.

## Common mistakes

- Entering a non-square matrix or the wrong number of values in a row.
- Trying to calculate an inverse for a singular matrix.
- Confusing the adjoint (adjugate) with the conjugate transpose.
- Reading eigenvectors as rows; NumPy stores them in columns.
- Expecting exact decimal output from floating-point calculations.

## Complexity

For an $n\times n$ dense matrix, determinant, inverse, rank and general eigenvalue calculations are typically cubic-time operations, $O(n^3)$. The cofactor-based adjugate shown here computes many $(n-1)\times(n-1)$ determinants and is more expensive for large matrices; it is intended for learning the definition.

## Viva questions

1. What is a square matrix?
2. When is a matrix singular?
3. State the condition for existence of an inverse.
4. Define minor and cofactor.
5. What is the adjugate of a matrix?
6. Define rank.
7. What is an eigenvalue and eigenvector?
8. What is the characteristic equation?
9. Why are eigenvectors stored column-wise by NumPy?
10. Why can floating-point answers have small errors?


## Viva answers

1. **What is a square matrix?** A matrix with the same number of rows and columns.
2. **When is a matrix singular?** When its determinant is zero; it has no ordinary inverse.
3. **When does an inverse exist?** When the matrix is square and has full rank (equivalently, non-zero determinant).
4. **What are minor and cofactor?** A minor is the determinant after deleting a row and column; a cofactor is the signed minor.
5. **What is the adjugate?** The transpose of the cofactor matrix.
6. **What is rank?** The maximum number of linearly independent rows or columns.
7. **What are eigenvalues and eigenvectors?** Values and non-zero vectors satisfying $Av=\lambda v$.
8. **What is the characteristic equation?** $\det(A-\lambda I)=0$.
9. **Why are eigenvectors columns in NumPy?** Each returned column corresponds to the eigenvalue at the same index.
10. **Why can answers have small decimal errors?** Computers use finite-precision floating-point arithmetic.
