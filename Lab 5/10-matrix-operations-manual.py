"""
Q10: Perform matrix operations using nested Python lists and loops.
No third-party library is required.
"""


def read_matrix(name):
    """Read a rectangular integer matrix as a list of lists."""
    try:
        rows = int(input(f"Enter rows in Matrix {name}: "))
        cols = int(input(f"Enter columns in Matrix {name}: "))
    except ValueError:
        raise ValueError("Rows and columns must be whole numbers.")

    if rows <= 0 or cols <= 0:
        raise ValueError("Matrix dimensions must be positive.")

    matrix = []
    print(f"Enter Matrix {name} row-wise (separate values with spaces):")
    for i in range(rows):
        try:
            row = list(map(int, input(f"Row {i + 1}: ").split()))
        except ValueError:
            raise ValueError("Matrix entries must be whole numbers.")

        if len(row) != cols:
            raise ValueError(f"Row {i + 1} must contain exactly {cols} values.")
        matrix.append(row)

    return matrix


def transpose(matrix):
    """Turn rows into columns."""
    return [
        [matrix[i][j] for i in range(len(matrix))]
        for j in range(len(matrix[0]))
    ]


def add_matrices(a, b):
    rows, cols = len(a), len(a[0])
    return [
        [a[i][j] + b[i][j] for j in range(cols)]
        for i in range(rows)
    ]


def subtract_matrices(a, b):
    rows, cols = len(a), len(a[0])
    return [
        [a[i][j] - b[i][j] for j in range(cols)]
        for i in range(rows)
    ]


def multiply_matrices(a, b):
    """Multiply A (r x k) by B (k x c) using three loops."""
    rows, common, cols = len(a), len(b), len(b[0])
    result = []

    for i in range(rows):
        row = []
        for j in range(cols):
            total = 0
            for k in range(common):
                total += a[i][k] * b[k][j]
            row.append(total)
        result.append(row)

    return result


def main():
    try:
        a = read_matrix("A")
        b = read_matrix("B")
    except ValueError as error:
        print("Input error:", error)
        return

    print("\nMatrix A:", a)
    print("Matrix B:", b)

    if len(a) == len(b) and len(a[0]) == len(b[0]):
        print("\nAddition (A + B):", add_matrices(a, b))
        print("Subtraction (A - B):", subtract_matrices(a, b))
    else:
        print("\nAddition and subtraction require matrices of the same order.")

    if len(a[0]) == len(b):
        print("\nMultiplication (A x B):", multiply_matrices(a, b))
    else:
        print("\nMultiplication is not possible: columns of A must equal rows of B.")

    print("\nTranspose of A:", transpose(a))
    print("Transpose of B:", transpose(b))


if __name__ == "__main__":
    main()
