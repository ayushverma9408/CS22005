from scipy.integrate import quad


def f(x):
    return x**3 + 2*x + 5


a = 0
b = 2

# quad returns the estimated integral and an estimate of its absolute error.
result, error = quad(f, a, b)

# Antiderivative: x^4/4 + x^2 + 5x
exact = (b**4 / 4 + b**2 + 5*b) - (a**4 / 4 + a**2 + 5*a)

print("Function: f(x) = x^3 + 2x + 5")
print(f"Limits: {a} to {b}")
print(f"Numerical integration result: {result:.8f}")
print(f"Estimated numerical error: {error:.2e}")
print(f"Exact result (for comparison): {exact:.8f}")
