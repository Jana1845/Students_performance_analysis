import matplotlib
matplotlib.use("Agg")
import pandas as pd, numpy as np, matplotlib.pyplot as plt, os

if not os.path.exists("students.csv"):
    sample = pd.DataFrame({
        "Name": ["Arav", "Priya", "Kavin", "Divya", "Rahul", "Sneha", "Vijay", "Meena", "Arjun", "Lakshmi"],
        "Department": ["CSE", "ECE", "CSE", "MECH", "ECE", "CSE", "MECH", "ECE", "CSE", "MECH"],
        "StudyHours": [5, 3, 6, 2, 4, 7, 3, 5, 6, 2],
        "Attendance": [90, 75, 95, 60, 80, 98, 70, 85, 92, 65],
        "Marks": [85, 65, 92, 55, 72, 95, 60, 78, 88, 50]
    })
    sample.to_csv("students.csv", index=False)
    print("students.csv create panniten!")

df = pd.read_csv("students.csv")

print(df.head()); print(df.shape); df.info()
print(df.columns.tolist())
print("Duplicates:", df.duplicated().sum()); print(df.isnull().sum()); print(df.describe())
df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

plt.figure(figsize=(8,5))
plt.hist(df["Marks"], bins=12, color="violet", edgecolor="white")
plt.title("Marks Distribution"); plt.xlabel("Marks"); plt.ylabel("Students Count")
plt.grid(axis="y", alpha=0.3)
plt.savefig("hist.png")
plt.show()

plt.figure(figsize=(8,5))
df.groupby("Department")["Marks"].mean().plot(kind="bar", color="teal", edgecolor="black")
plt.title("Department-wise Average Marks"); plt.xlabel("Department"); plt.ylabel("Avg Marks")
plt.xticks(rotation=30); plt.tight_layout()
plt.savefig("bar.png")
plt.show()

plt.figure(figsize=(7,5))
plt.scatter(df["StudyHours"], df["Marks"], color="red", alpha=0.5)
plt.title("Study Hours vs Marks"); plt.xlabel("Study Hours"); plt.ylabel("Marks")
plt.grid(alpha=0.3)
plt.savefig("scatter.png")
plt.show()

plt.figure(figsize=(6,5))
plt.boxplot(df["Marks"], patch_artist=True)
plt.title("Marks Box Plot"); plt.ylabel("Marks")
plt.savefig("box.png")
plt.show()

corr = df.select_dtypes(include=np.number).corr()
print(corr)

print(df.groupby("Department")["Marks"].mean().sort_values(ascending=False))
print(df[["StudyHours", "Attendance", "Marks"]].corr()["Marks"])

Q1, Q3 = df["Marks"].quantile([0.25, 0.75]); IQR = Q3 - Q1
print(df[(df["Marks"] < Q1 - 1.5*IQR) | (df["Marks"] > Q3 + 1.5*IQR)])
print("All graphs saved!")
