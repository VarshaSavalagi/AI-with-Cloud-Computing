import pandas as pd

print("\n===== DATA DOCTOR =====\n")

# Load dataset
df = pd.read_csv("employees.csv")

print("Original Dataset Shape:")
print(df.shape)

# Missing values before cleaning
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Standardize text columns
df["Department"] = df["Department"].str.strip().str.title()
df["Name"] = df["Name"].str.strip().str.title()

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCleaned Dataset Shape:")
print(df.shape)

# Save cleaned dataset
df.to_csv("cleaned_employees.csv", index=False)

print("\nDataset cleaned successfully!")
print("Cleaned file saved as: cleaned_employees.csv")

print("\nWhy Data Cleaning Matters?")
print("1. Improves data quality.")
print("2. Removes inconsistencies.")
print("3. Increases model accuracy.")
print("4. Reduces errors during analysis.")
print("5. Produces reliable AI and ML results.")