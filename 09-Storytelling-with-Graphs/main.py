import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

print("\n===== STORYTELLING WITH GRAPHS =====\n")

# -------------------------
# Bar Chart
# -------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

print("✓ Bar Chart Created")

# -------------------------
# Pie Chart
# -------------------------
plt.figure(figsize=(7, 7))
category_sales.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Sales Distribution by Category")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.close()

print("✓ Pie Chart Created")

# -------------------------
# Histogram
# -------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["Sales"], bins=5)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram.png")
plt.close()

print("✓ Histogram Created")

# -------------------------
# Data Story
# -------------------------
print("\n===== DATA STORY =====\n")

print("Technology products generate the highest total sales.")
print("Furniture is the second highest-performing category.")
print("Books contribute the smallest share of overall sales.")
print("The pie chart shows Technology dominates overall revenue.")
print("Most sales values are concentrated in the medium range.")