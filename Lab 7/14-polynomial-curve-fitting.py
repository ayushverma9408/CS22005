import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def polynomial(x, a, b, c):
    return a * x**2 + b * x + c


x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([6, 17, 34, 57, 86, 121], dtype=float)

coeff, covariance = curve_fit(polynomial, x, y)
a, b, c = coeff

print("Polynomial coefficients:")
print(f"a = {a:.2f}")
print(f"b = {b:.2f}")
print(f"c = {c:.2f}")
print(f"Fitted polynomial: y = {a:.2f}x^2 + {b:.2f}x + {c:.2f}")

x_fit = np.linspace(min(x), max(x), 200)
y_fit = polynomial(x_fit, a, b, c)

plt.scatter(x, y, label="Original Data")
plt.plot(x_fit, y_fit, label="Fitted Curve")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Second-Degree Polynomial Fitting")
plt.legend()
plt.grid(True)
plt.show()
