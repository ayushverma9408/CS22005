import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def polynomial(x, a, b, c):
    """Second-degree polynomial: y = ax^2 + bx + c."""
    return a * x**2 + b * x + c


# Given experimental data points.
x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([6, 17, 34, 57, 86, 121], dtype=float)

if len(x) != len(y) or len(x) < 3:
    raise ValueError("A quadratic fit needs at least three matching data points.")

coeff, covariance = curve_fit(polynomial, x, y)
a, b, c = coeff

y_predicted = polynomial(x, a, b, c)
residuals = y - y_predicted
rmse = np.sqrt(np.mean(residuals**2))

print("Polynomial coefficients:")
print(f"a = {a:.4f}")
print(f"b = {b:.4f}")
print(f"c = {c:.4f}")
print(f"Fitted polynomial: y = {a:.4f}x^2 + {b:.4f}x + {c:.4f}")
print(f"Root mean square error: {rmse:.6f}")

x_fit = np.linspace(x.min(), x.max(), 200)
y_fit = polynomial(x_fit, a, b, c)

plt.scatter(x, y, label="Original data")
plt.plot(x_fit, y_fit, label="Fitted quadratic curve")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Second-Degree Polynomial Curve Fitting")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
