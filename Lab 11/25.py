import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

sales = [45000, 52000, 48000, 61000, 58000, 65000,
         62000, 70000, 68000, 75000, 72000, 80000]

# Check that every month has one corresponding sales value.
if len(months) != len(sales):
    raise ValueError("The number of months and sales values must be equal.")

# Find the maximum and minimum sales and their month names.
high = max(sales)
low = min(sales)
high_month = months[sales.index(high)]
low_month = months[sales.index(low)]

print("Highest Sales:", high_month, high)
print("Lowest Sales:", low_month, low)

# Line chart: useful for observing the monthly trend.
plt.figure(figsize=(9, 4))
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales - Line Chart")
plt.xlabel("Months")
plt.ylabel("Sales (Rs)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

# Bar chart: useful for comparing individual months.
plt.figure(figsize=(9, 4))
plt.bar(months, sales)
plt.title("Monthly Sales - Bar Chart")
plt.xlabel("Months")
plt.ylabel("Sales (Rs)")
plt.tight_layout()
plt.show()
