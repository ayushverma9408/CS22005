from scipy.optimize import minimize


def f(v):
    x, y = v
    return (x - 2)**2 + (y - 2)**2


initial_guess = [0, 0]
result = minimize(f, initial_guess)

print("Objective function: f(x, y) = (x - 2)^2 + (y - 2)^2")
print("Initial guess:", initial_guess)
print(f"Minimum value found: {result.fun:.8f}")
print(f"Point found: x = {result.x[0]:.8f}, y = {result.x[1]:.8f}")
print("Optimization successful:", result.success)
print("Optimizer message:", result.message)

# For this function, the theoretical global minimum is exactly at (2, 2).
print("Theoretical minimum: f(2, 2) = 0")
