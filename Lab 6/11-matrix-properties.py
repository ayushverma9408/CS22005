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

det = np.linalg.det(a)
rank = np.linalg.matrix_rank(a)

print(f"\nDeterminant: {det:.2f}")
print("Rank:", rank)

if abs(det) > 1e-10:
    print("\nInverse:")
    print(np.round(np.linalg.inv(a), 2))
else:
    print("\nInverse does not exist because the matrix is singular.")
