"""
Q9: Calculate descriptive statistics manually, without NumPy.
The standard deviation uses the population formula (divide by n).
"""

marks = [78, 85, 92, 67, 88, 73, 95, 81, 76, 89]
temperatures = [28.5, 30.2, 29.8, 31.4, 27.9, 32.1, 30.5]
sales = [12500, 13800, 14200, 11900, 15100, 14750, 16000]


def statistics(data, name):
    """Calculate and display statistics using basic Python operations."""
    if not data:
        print(f"\n{name}: no data available.")
        return

    # Mean = sum of all values / number of values.
    total = 0
    for value in data:
        total += value
    mean = total / len(data)

    # Sorting puts values in order, making the middle value(s) easy to find.
    ordered = sorted(data)
    n = len(ordered)
    if n % 2 == 0:
        median = (ordered[n // 2 - 1] + ordered[n // 2]) / 2
    else:
        median = ordered[n // 2]

    # Population variance = average squared distance from the mean.
    squared_diff = 0
    for value in data:
        squared_diff += (value - mean) ** 2
    variance = squared_diff / n
    standard_deviation = variance ** 0.5

    print(f"\n{name}")
    print(f"Mean: {mean:.2f}")
    print(f"Median: {median:.2f}")
    print(f"Population standard deviation: {standard_deviation:.2f}")
    print(f"Minimum: {min(data):.2f}")
    print(f"Maximum: {max(data):.2f}")


statistics(marks, "Marks")
statistics(temperatures, "Temperatures")
statistics(sales, "Sales")
