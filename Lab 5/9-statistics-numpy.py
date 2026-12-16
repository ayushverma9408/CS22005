"""
Q9: Calculate descriptive statistics using NumPy.
The standard deviation is population standard deviation (ddof=0).
"""

import numpy as np

marks = [78, 85, 92, 67, 88, 73, 95, 81, 76, 89]
temperatures = [28.5, 30.2, 29.8, 31.4, 27.9, 32.1, 30.5]
sales = [12500, 13800, 14200, 11900, 15100, 14750, 16000]


def statistics(data, name):
    """Print common descriptive statistics for a non-empty dataset."""
    values = np.array(data, dtype=float)

    if values.size == 0:
        print(f"\n{name}: no data available.")
        return

    print(f"\n{name}")
    print(f"Mean: {np.mean(values):.2f}")
    print(f"Median: {np.median(values):.2f}")
    print(f"Population standard deviation: {np.std(values):.2f}")
    print(f"Minimum: {np.min(values):.2f}")
    print(f"Maximum: {np.max(values):.2f}")


statistics(marks, "Marks")
statistics(temperatures, "Temperatures")
statistics(sales, "Sales")
