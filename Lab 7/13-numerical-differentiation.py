import numpy as np
from scipy.differentiate import derivative


def f(x):
    return np.sin(x) + np.cos(x)


x = 0.5
result = derivative(f, x)

print(f"Function: sin(x) + cos(x)")
print(f"Derivative at x = {x}: {result.df:.6f}")
print(f"Estimated error: {result.error:.2e}")
