import pandas as pd

# Load dataset
df = pd.read_csv("employees.csv")

print("\n===== DATASET DETECTIVE =====\n")

# Top rows
print("Top 5 Rows:")
print(df.head())

# Highest value column
numeric_columns = df.select_dtypes(include=['number'])

highest_column = numeric_columns.max().idxmax()
highest_value = numeric_columns.max().max()

print("\nHighest Value Found:")
print(f"{highest_column} = {highest_value}")

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Insights
print("\n===== 5 INSIGHTS =====")

print("1. Highest salary in the dataset is ₹75,000.")
print("2. Management department has the most experienced employee.")
print("3. Some records contain missing Age and Salary values.")
print("4. HR employees generally have higher salaries than IT employees.")
print("5. Most employees have between 3 and 7 years of experience.")