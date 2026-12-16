def read_matrix(name):
    r = int(input(f"Enter rows in Matrix {name}: "))
    c = int(input(f"Enter columns in Matrix {name}: "))
    if r <= 0 or c <= 0:
        raise ValueError("Matrix dimensions must be positive.")

    print(f"Enter Matrix {name} row-wise:")
    a = []
    for i in range(r):
        row = list(map(int, input().split()))
        if len(row) != c:
            raise ValueError(f"Each row of Matrix {name} must contain {c} values.")
        a.append(row)
    return a


def transpose(a):
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


a = read_matrix("A")
b = read_matrix("B")

print("\nMatrix A:", a)
print("Matrix B:", b)

if len(a) == len(b) and len(a[0]) == len(b[0]):
    r, c = len(a), len(a[0])
    add = [[a[i][j] + b[i][j] for j in range(c)] for i in range(r)]
    sub = [[a[i][j] - b[i][j] for j in range(c)] for i in range(r)]
    print("\nAddition:", add)
    print("Subtraction (A - B):", sub)
else:
    print("\nAddition and subtraction require matrices of the same order.")

if len(a[0]) == len(b):
    r, c, k = len(a), len(b[0]), len(b)
    mul = []
    for i in range(r):
        row = []
        for j in range(c):
            total = 0
            for p in range(k):
                total += a[i][p] * b[p][j]
            row.append(total)
        mul.append(row)
    print("\nMultiplication (A x B):", mul)
else:
    print("\nMultiplication is not possible: columns of A must equal rows of B.")

print("\nTranspose of A:", transpose(a))
print("Transpose of B:", transpose(b))
