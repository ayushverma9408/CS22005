"""
Q8: Analyse mid-semester and end-semester marks using NumPy.

Rows represent students and columns represent subjects. NumPy's axis=1
means calculate across the columns of each student row.
"""

import numpy as np

students = ["S1", "S2", "S3", "S4", "S5"]
subjects = ["Mathematics", "Physics", "Chemistry", "English"]

mid = np.array([
    [65, 70, 68, 72],
    [78, 75, 80, 77],
    [55, 60, 58, 62],
    [82, 85, 80, 88],
    [70, 68, 72, 74]
], dtype=float)

end = np.array([
    [72, 78, 75, 80],
    [84, 82, 86, 83],
    [65, 68, 66, 70],
    [88, 90, 85, 92],
    [78, 75, 80, 82]
], dtype=float)

# Check that the two mark tables have matching dimensions.
if mid.shape != end.shape:
    raise ValueError("Mid-semester and end-semester tables must match.")

# Sum and average across each row: one result per student.
mid_total = np.sum(mid, axis=1)
end_total = np.sum(end, axis=1)
mid_avg = np.mean(mid, axis=1)
end_avg = np.mean(end, axis=1)

# Percentage change = (new - old) / old * 100.
# All mid-semester totals are positive, so division is safe.
improvement = ((end_total - mid_total) / mid_total) * 100

print("Student-wise Results")
for i, student in enumerate(students):
    print(f"\n{student}")
    print(f"Mid-semester total: {mid_total[i]:.0f}")
    print(f"End-semester total: {end_total[i]:.0f}")
    print(f"Mid-semester average: {mid_avg[i]:.2f}")
    print(f"End-semester average: {end_avg[i]:.2f}")
    print(f"Percentage improvement: {improvement[i]:.2f}%")

# Calculate each student's percentage change in each subject.
subject_improvement = ((end - mid) / mid) * 100

# axis=0 means average down the student rows, leaving one result per subject.
class_subject_improvement = np.mean(subject_improvement, axis=0)

print("\nSubject-wise average percentage improvement:")
for j, subject in enumerate(subjects):
    print(f"{subject}: {class_subject_improvement[j]:.2f}%")
