import numpy as np

marks = [78, 85, 92, 67, 88, 73, 95, 81, 76, 89]
temperatures = [28.5, 30.2, 29.8, 31.4, 27.9, 32.1, 30.5]
sales = [12500, 13800, 14200, 11900, 15100, 14750, 16000]


def statistics(data, name):
    a = np.array(data)

    print("\n", name)
    print("Mean:", np.mean(a))
    print("Median:", np.median(a))
    print("Standard Deviation:", np.std(a))
    print("Minimum:", np.min(a))
    print("Maximum:", np.max(a))


statistics(marks, "Marks")
statistics(temperatures, "Temperatures")
statistics(sales, "Sales")
