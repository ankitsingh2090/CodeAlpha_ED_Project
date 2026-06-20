import pandas as pd
import matplotlib.pyplot as plt

# Student Dataset
student = {
    "Name": ["Ankit", "Rahul", "Aman", "Riya"],
    "Age": [21, 22, 20, 23],
    "Marks": [85, 90, 78, 88]
}

# DataFrame Create
df = pd.DataFrame(student)

# Display Dataset
print("========== STUDENT DATA ==========")
print(df)

# EDA Analysis
print("\n========== EDA RESULTS ==========")

print("Total Students :", len(df))

print("Average Marks :", df["Marks"].mean())

print("Highest Marks :", df["Marks"].max())

print("Lowest Marks :", df["Marks"].min())

# Top Student
top_student = df.loc[df["Marks"].idxmax(), "Name"]
print("Top Student :", top_student)

# Data Visualization
plt.bar(df["Name"], df["Marks"])

plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()