"""
Q10: Perform matrix addition, subtraction, multiplication and transpose
using NumPy arrays.
"""

import numpy as np


def read_matrix(name):
    """Read a rectangular integer matrix and return it as a NumPy array."""
    try:
        rows = int(input(f"Enter rows in Matrix {name}: "))
        cols = int(input(f"Enter columns in Matrix {name}: "))
    except ValueError:
        raise ValueError("Rows and columns must be whole numbers.")

    if rows <= 0 or cols <= 0:
        raise ValueError("Matrix dimensions must be positive.")

    print(f"Enter Matrix {name} row-wise (separate values with spaces):")
    data = []
    for i in range(rows):
        try:
            row = list(map(int, input(f"Row {i + 1}: ").split()))
        except ValueError:
            raise ValueError("Matrix entries must be whole numbers.")

        if len(row) != cols:
            raise ValueError(f"Row {i + 1} must contain exactly {cols} values.")
        data.append(row)

    return np.array(data)


def main():
    try:
        a = read_matrix("A")
        b = read_matrix("B")
    except ValueError as error:
        print("Input error:", error)
        return

    print("\nMatrix A:\n", a)
    print("\nMatrix B:\n", b)

    if a.shape == b.shape:
        print("\nAddition (A + B):\n", a + b)
        print("\nSubtraction (A - B):\n", a - b)
    else:
        print("\nAddition and subtraction require matrices of the same order.")

    if a.shape[1] == b.shape[0]:
        print("\nMultiplication (A x B):\n", a @ b)
    else:
        print("\nMultiplication is not possible: columns of A must equal rows of B.")

    print("\nTranspose of A:\n", a.T)
    print("\nTranspose of B:\n", b.T)


if __name__ == "__main__":
    main()
