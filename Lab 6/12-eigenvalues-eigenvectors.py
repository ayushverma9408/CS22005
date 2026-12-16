import numpy as np


def read_matrix():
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


try:
    a = read_matrix()
except ValueError as e:
    print("Invalid input:", e)
    raise SystemExit

print("\nMatrix:")
print(a)

eigenvalues, eigenvectors = np.linalg.eig(a)

print("\nEigenvalues:")
for i, value in enumerate(eigenvalues, start=1):
    print(f"lambda{i} = {value:.4f}")

print("\nEigenvectors (each column belongs to the eigenvalue in the same position):")
print(np.round(eigenvectors, 4))

print("\nCheck A @ V = V @ D:")
print(np.allclose(a @ eigenvectors, eigenvectors @ np.diag(eigenvalues)))
