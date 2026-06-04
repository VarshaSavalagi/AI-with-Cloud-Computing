import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

print("\n===== CUSTOMER SEGMENTATION =====\n")

# Load dataset
df = pd.read_csv("mall_customers.csv")

# Features for clustering
X = df[["AnnualIncome", "SpendingScore"]]

# Train K-Means Model
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)

df["Cluster"] = kmeans.fit_predict(X)

print("Customer Groups Created Successfully!\n")

# Cluster Summary
for cluster in sorted(df["Cluster"].unique()):
    count = len(df[df["Cluster"] == cluster])
    print(f"Cluster {cluster}: {count} customers")

# Visualization
plt.figure(figsize=(8,6))

plt.scatter(
    df["AnnualIncome"],
    df["SpendingScore"],
    c=df["Cluster"]
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")

plt.savefig("customer_segments.png")

print("\nVisualization saved as customer_segments.png")

# Customer Group Interpretation
print("\nCustomer Group Insights:")

print("Cluster 0 → Moderate Income Customers")
print("Cluster 1 → High Spending Customers")
print("Cluster 2 → Low Spending Customers")