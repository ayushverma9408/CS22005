import numpy as np
from scipy.differentiate import derivative


def f(x):
    return np.sin(x) + np.cos(x)


x = 0.5

# SciPy estimates the derivative numerically near x.
result = derivative(f, x)

# The exact derivative is cos(x) - sin(x), used only for comparison.
exact = np.cos(x) - np.sin(x)

print("Function: f(x) = sin(x) + cos(x)")
print(f"Point: x = {x}")
print(f"Numerical derivative: {result.df:.8f}")
print(f"Estimated numerical error: {result.error:.2e}")
print(f"Exact derivative (for comparison): {exact:.8f}")
print(f"Converged successfully: {result.success}")
