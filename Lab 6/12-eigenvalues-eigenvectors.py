import numpy as np

n = int(input("Enter size of square matrix: "))
a = []

print("Enter matrix elements row-wise:")
for i in range(n):
    row = list(map(float, input().split()))
    if len(row) != n:
        raise ValueError(f"Each row must contain exactly {n} elements.")
    a.append(row)

a = np.array(a)

print("\nMatrix:")
print(a)

eigenvalues, eigenvectors = np.linalg.eig(a)

print("\nEigenvalues:")
for value in eigenvalues:
    print(f"{value:.2f}")

print("\nEigenvectors:")
print(np.round(eigenvectors, 2))
