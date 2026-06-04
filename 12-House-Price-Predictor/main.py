import pandas as pd
from sklearn.linear_model import LinearRegression

print("\n===== HOUSE PRICE PREDICTOR =====\n")

# Load dataset
df = pd.read_csv("house_prices.csv")

print("Dataset Preview:\n")
print(df.head())

# Features and Label
X = df[["Area"]]
y = df["Price"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Predict for a new house
new_area = 1800
predicted_price = model.predict([[new_area]])

print("\nModel Trained Successfully!")

print(f"\nNew House Area: {new_area} sq.ft")
print(f"Predicted House Price: ₹{predicted_price[0]:,.0f}")

print("\nModel Information")
print(f"Slope (Coefficient): {model.coef_[0]:.2f}")
print(f"Intercept: {model.intercept_:.2f}")