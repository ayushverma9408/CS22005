from pathlib import Path

import matplotlib.pyplot as plt

students = ["S1", "S2", "S3", "S4", "S5",
            "S6", "S7", "S8", "S9", "S10"]

hours = [8, 10, 12, 15, 18, 20, 7, 14, 16, 22]
scores = [65, 72, 75, 82, 88, 90, 60, 80, 85, 95]

if not (len(students) == len(hours) == len(scores)):
    raise ValueError("Student, hour and score lists must have equal lengths.")

output_dir = Path(__file__).with_name("outputs")
output_dir.mkdir(exist_ok=True)

# HISTOGRAM: groups numerical values into intervals called bins.
plt.figure(figsize=(7, 4))
plt.hist(hours, bins=5, edgecolor="black")
plt.title("Distribution of Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.tight_layout()
hours_file = output_dir / "26_study_hours_histogram.png"
plt.savefig(hours_file, dpi=150)
plt.show()
plt.close()

plt.figure(figsize=(7, 4))
plt.hist(scores, bins=5, edgecolor="black")
plt.title("Distribution of Examination Scores")
plt.xlabel("Examination Scores")
plt.ylabel("Number of Students")
plt.tight_layout()
scores_file = output_dir / "26_scores_histogram.png"
plt.savefig(scores_file, dpi=150)
plt.show()
plt.close()

# SCATTER PLOT: each dot represents one student's (hours, score) pair.
plt.figure(figsize=(7, 4))
plt.scatter(hours, scores)
plt.title("Study Hours vs Examination Scores")
plt.xlabel("Study Hours per Week")
plt.ylabel("Examination Scores")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
scatter_file = output_dir / "26_hours_vs_scores_scatter.png"
plt.savefig(scatter_file, dpi=150)
plt.show()
plt.close()

print("Charts saved in:", output_dir)
