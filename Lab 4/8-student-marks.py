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

# Total and average marks of each student
mid_total = np.sum(mid, axis=1)
end_total = np.sum(end, axis=1)
mid_avg = np.mean(mid, axis=1)
end_avg = np.mean(end, axis=1)

# Percentage improvement in the total marks
improvement = ((end_total - mid_total) / mid_total) * 100

print("Student-wise Results")
for i in range(len(students)):
    print(f"\n{students[i]}")
    print(f"Mid-semester total: {mid_total[i]:.0f}")
    print(f"End-semester total: {end_total[i]:.0f}")
    print(f"Mid-semester average: {mid_avg[i]:.2f}")
    print(f"End-semester average: {end_avg[i]:.2f}")
    print(f"Percentage improvement: {improvement[i]:.2f}%")

# Subject-wise percentage improvement across the class
subject_improvement = ((end - mid) / mid) * 100
print("\nSubject-wise percentage improvement:")
for j in range(len(subjects)):
    print(f"{subjects[j]}: {np.mean(subject_improvement[:, j]):.2f}% average improvement")
