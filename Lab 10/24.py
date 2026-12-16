from pathlib import Path
import pandas as pd

data = {
    "Name": ["Ayush", "Rahul", "Priya", "Rahul"],
    "Age": [19, 20, None, 20],
    "Marks": [85, None, 92, None]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Fill missing numeric values with the mean of their respective columns.
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# Remove rows that became identical after missing values were filled.
df = df.drop_duplicates()

# Convert Age from a floating-point value to a whole number.
df["Age"] = df["Age"].round().astype(int)

print("\nCleaned Data:")
print(df.to_string(index=False))

# Save the cleaned table beside this Python file.
output_file = Path(__file__).with_name("cleaned_data.csv")
df.to_csv(output_file, index=False)

print("\nCleaned data saved to:", output_file)
