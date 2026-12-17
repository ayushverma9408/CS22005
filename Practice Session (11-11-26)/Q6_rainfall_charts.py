# Q6. Rainfall Charts (Matplotlib)

from pathlib import Path

import matplotlib.pyplot as plt

months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

rain = [12, 18, 35, 80, 150, 290, 340, 310, 220, 90, 30, 15]

yearly_average = sum(rain) / len(rain)
wettest_index = rain.index(max(rain))
driest_index = rain.index(min(rain))

print(f"Yearly average rainfall: {yearly_average:.2f} mm")
print(f"Wettest month: {months[wettest_index]} ({rain[wettest_index]} mm)")
print(f"Driest month: {months[driest_index]} ({rain[driest_index]} mm)")

# A month is highlighted only when its rainfall is strictly above average.
bar_colors = [
    "tab:orange" if value > yearly_average else "tab:blue"
    for value in rain
]

fig, axes = plt.subplots(1, 2, figsize=(15, 5))

# (a) Line chart with markers.
axes[0].plot(months, rain, marker="o", linewidth=2)
axes[0].set_title("Monthly Rainfall — Line Chart")
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Rainfall (mm)")
axes[0].tick_params(axis="x", rotation=45)
axes[0].grid(True, linestyle="--", alpha=0.5)

# (b) Bar chart with above-average months highlighted.
axes[1].bar(months, rain, color=bar_colors)
axes[1].axhline(
    yearly_average,
    color="red",
    linestyle="--",
    label=f"Yearly average = {yearly_average:.1f} mm"
)
axes[1].set_title("Monthly Rainfall — Above-average Months Highlighted")
axes[1].set_xlabel("Month")
axes[1].set_ylabel("Rainfall (mm)")
axes[1].tick_params(axis="x", rotation=45)
axes[1].legend()

fig.suptitle("City's Monthly Rainfall")
fig.tight_layout()

output_file = Path(__file__).with_name("rainfall_charts.png")
fig.savefig(output_file, dpi=150, bbox_inches="tight")
print("Chart saved as:", output_file.name)

plt.show()
