import numpy as np


def read_matrix():
    """Read a non-empty square matrix from the user."""
    n = int(input("Enter size of square matrix: "))
    if n <= 0:
        raise ValueError("Matrix size must be a positive integer.")

    a = []
    print("Enter matrix elements row-wise:")
    for i in range(n):
        row = list(map(float, input(f"Row {i + 1}: ").split()))
        if len(row) != n:
            raise ValueError(f"Row {i + 1} must contain exactly {n} elements.")
        a.append(row)

    return np.array(a, dtype=float)


def adjoint(a):
    """Return the adjugate (transpose of the cofactor matrix)."""
    n = len(a)

    if n == 1:
        return np.array([[1.0]])

    cof = np.zeros((n, n), dtype=float)

    for i in range(n):
        for j in range(n):
            minor = np.delete(np.delete(a, i, axis=0), j, axis=1)
            cof[i, j] = ((-1) ** (i + j)) * np.linalg.det(minor)

    return cof.T


try:
    a = read_matrix()
except ValueError as e:
    print("Invalid input:", e)
    raise SystemExit

print("\nMatrix:")
print(a)

det = np.linalg.det(a)
rank = np.linalg.matrix_rank(a)

print(f"\nDeterminant: {det:.4f}")
print("Rank:", rank)
print("\nAdjoint (adjugate):")
print(np.round(adjoint(a), 4))

if rank == len(a):
    print("\nInverse:")
    print(np.round(np.linalg.inv(a), 4))
else:
    print("\nInverse does not exist because the matrix is singular.")
