import numpy as np


def read_matrix(name):
    r = int(input(f"Enter rows in Matrix {name}: "))
    c = int(input(f"Enter columns in Matrix {name}: "))
    if r <= 0 or c <= 0:
        raise ValueError("Matrix dimensions must be positive.")

    print(f"Enter Matrix {name} row-wise:")
    data = []
    for i in range(r):
        row = list(map(int, input().split()))
        if len(row) != c:
            raise ValueError(f"Each row of Matrix {name} must contain {c} values.")
        data.append(row)
    return np.array(data)


a = read_matrix("A")
b = read_matrix("B")

print("\nMatrix A:")
print(a)
print("\nMatrix B:")
print(b)

if a.shape == b.shape:
    print("\nAddition:")
    print(a + b)
    print("\nSubtraction (A - B):")
    print(a - b)
else:
    print("\nAddition and subtraction require matrices of the same order.")

if a.shape[1] == b.shape[0]:
    print("\nMultiplication (A x B):")
    print(np.dot(a, b))
else:
    print("\nMultiplication is not possible: columns of A must equal rows of B.")

print("\nTranspose of A:")
print(a.T)
print("\nTranspose of B:")
print(b.T)
