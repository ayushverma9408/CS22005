from pathlib import Path

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "Mathematics": [78, 85, 67, 90, 73, 81, 69, 94, 76, 88],
    "Physics": [72, 88, 70, 92, 75, 79, 68, 90, 74, 85],
    "Chemistry": [75, 82, 65, 88, 78, 83, 72, 92, 79, 86],
    "English": [80, 84, 72, 91, 76, 80, 70, 95, 77, 89]
}

df = pd.DataFrame(data)
output_dir = Path(__file__).with_name("outputs")
output_dir.mkdir(exist_ok=True)

print("Student Data:")
print(df.to_string(index=False))

# BOX PLOT: compare the spread and median of each subject's marks.
plt.figure(figsize=(8, 5))
sns.boxplot(data=df)
plt.title("Subject-wise Score Distribution")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.tight_layout()
box_file = output_dir / "27_subject_boxplot.png"
plt.savefig(box_file, dpi=150)
plt.show()
plt.close()

# PAIR PLOT: compare every pair of numerical subject columns.
pair_figure = sns.pairplot(df)
pair_figure.fig.suptitle("Pairwise Subject Score Relationships", y=1.02)
pair_file = output_dir / "27_subject_pairplot.png"
pair_figure.savefig(pair_file, dpi=150, bbox_inches="tight")
plt.show()
plt.close("all")

# HEATMAP: show correlation values using colour intensity.
corr = df.corr(numeric_only=True)
plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f")
plt.title("Subject Score Correlation Heatmap")
plt.tight_layout()
heatmap_file = output_dir / "27_subject_correlation_heatmap.png"
plt.savefig(heatmap_file, dpi=150)
plt.show()
plt.close()

print("Charts saved in:", output_dir)
