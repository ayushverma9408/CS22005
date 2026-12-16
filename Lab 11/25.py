from pathlib import Path

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

sales = [45000,  52000, 48000, 61000, 58000, 65000,
         62000, 70000, 68000, 75000, 72000, 80000]

if len(months) != len(sales):
    raise ValueError("The number of months and sales values must be equal.")

# Create an output folder beside this Python file.
output_dir = Path(__file__).with_name("outputs")
output_dir.mkdir(exist_ok=True)

# Find the highest and lowest sales and their corresponding months.
high = max(sales)
low = min(sales)
high_month = months[sales.index(high)]
low_month = months[sales.index(low)]

print("Highest Sales:", high_month, high)
print("Lowest Sales:", low_month, low)

# LINE CHART: useful for seeing how values change over time.
plt.figure(figsize=(9, 4))
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales - Line Chart")
plt.xlabel("Months")
plt.ylabel("Sales (Rs)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
line_file = output_dir / "25_monthly_sales_line.png"
plt.savefig(line_file, dpi=150)
plt.show()
plt.close()

# BAR CHART: useful for comparing separate categories.
plt.figure(figsize=(9, 4))
plt.bar(months, sales)
plt.title("Monthly Sales - Bar Chart")
plt.xlabel("Months")
plt.ylabel("Sales (Rs)")
plt.tight_layout()
bar_file = output_dir / "25_monthly_sales_bar.png"
plt.savefig(bar_file, dpi=150)
plt.show()
plt.close()

print("Charts saved in:", output_dir)
