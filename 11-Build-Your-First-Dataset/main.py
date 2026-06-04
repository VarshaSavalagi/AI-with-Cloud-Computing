import pandas as pd

print("\n===== BUILD YOUR FIRST DATASET =====\n")

# Load dataset
df = pd.read_csv("study_hours_vs_marks.csv")

print("Dataset:")
print(df)

# Features and Label
feature = "Study_Hours"
label = "Marks"

print("\nFeature (Input):", feature)
print("Label (Output):", label)

# Relationship Analysis
correlation = df["Study_Hours"].corr(df["Marks"])

print("\nRelationship Analysis")
print(f"Correlation between Study Hours and Marks: {correlation:.2f}")

if correlation > 0.8:
    print("Strong Positive Relationship Found")
elif correlation > 0.5:
    print("Moderate Positive Relationship Found")
else:
    print("Weak Relationship Found")

# Prediction Logic
print("\nPrediction Insight:")
print("Students who study more hours generally score higher marks.")