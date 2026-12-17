# Q4. Linear Equations and NumPy

import numpy as np

# Part (a): Solve A x = b.
A = np.array([
    [1, 1, 1],
    [0, 2, 5],
    [2, 5, -1]
], dtype=float)

b = np.array([6, -4, 27], dtype=float)

det_a = np.linalg.det(A)
rank_a = np.linalg.matrix_rank(A)

print("Coefficient matrix A:")
print(A)
print("\nConstant vector b:")
print(b)
print("\nDeterminant of A:", det_a)
print("Rank of A:", rank_a)

if not np.isclose(det_a, 0):
    x_inverse = np.linalg.inv(A) @ b
    x_solve = np.linalg.solve(A, b)

    print("\nSolution using inverse (x, y, z):")
    print(x_inverse)

    print("\nSolution using np.linalg.solve:")
    print(x_solve)

    print("Both methods agree:", np.allclose(x_inverse, x_solve))
else:
    print("A is singular; inverse method cannot be used.")

# Part (b): Each row is a student; each column is a test.
marks = np.array([
    [72, 65, 80],
    [88, 92, 79],
    [55, 60, 48],
    [91, 85, 94]
], dtype=float)

student_averages = np.mean(marks, axis=1)
test_highest = np.max(marks, axis=0)
class_average = np.mean(marks)

print("\nStudent averages:")
for i, avg in enumerate(student_averages, start=1):
    print(f"Student {i}: {avg:.2f}")

print("\nHighest score in each test:")
for i, score in enumerate(test_highest, start=1):
    print(f"Test {i}: {score:.0f}")

print(f"\nClass average (all 12 scores): {class_average:.2f}")
print("Students above class average:")
for i, avg in enumerate(student_averages, start=1):
    if avg > class_average:
        print(f"Student {i}: {avg:.2f}")
