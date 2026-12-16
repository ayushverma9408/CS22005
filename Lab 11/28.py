from pathlib import Path

import pandas as pd
import plotly.express as px

students = ["S1", "S2", "S3", "S4", "S5",
            "S6", "S7", "S8", "S9", "S10"]

marks = [78, 85, 67, 90, 73, 81, 69, 94, 76, 88]

if len(students) != len(marks):
    raise ValueError("Student and marks lists must have equal lengths.")

# Store the data in a DataFrame before plotting.
data = pd.DataFrame({
    "Student": students,
    "Mathematics": marks
})

fig = px.bar(
    data,
    x="Student",
    y="Mathematics",
    title="Students' Mathematics Marks",
    color="Mathematics",
    text="Mathematics",
    labels={"Student": "Students", "Mathematics": "Marks"}
)

fig.update_traces(textposition="outside")
fig.update_layout(
    yaxis_range=[0, 105],
    template="plotly_white"
)

# Display an interactive chart (hover, zoom and pan).
fig.show()
