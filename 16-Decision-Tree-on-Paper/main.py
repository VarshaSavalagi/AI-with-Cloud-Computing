import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import plot_tree
from sklearn.preprocessing import LabelEncoder

print("\n===== DECISION TREE ON PAPER =====\n")

# Load dataset
df = pd.read_csv("play_outside.csv")

print("Dataset Preview:\n")
print(df.head())

# Encode categorical data
weather_encoder = LabelEncoder()
temp_encoder = LabelEncoder()
play_encoder = LabelEncoder()

df["Weather"] = weather_encoder.fit_transform(df["Weather"])
df["Temperature"] = temp_encoder.fit_transform(df["Temperature"])
df["Play"] = play_encoder.fit_transform(df["Play"])

# Features and label
X = df[["Weather", "Temperature"]]
y = df["Play"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

print("\nDecision Tree Model Trained Successfully!")

# Prediction Example
sample_weather = weather_encoder.transform(["Sunny"])[0]
sample_temp = temp_encoder.transform(["Cool"])[0]

prediction = model.predict([[sample_weather, sample_temp]])

result = play_encoder.inverse_transform(prediction)

print("\nPrediction Example")
print("Weather: Sunny")
print("Temperature: Cool")
print("Should Play Outside?:", result[0])

# Create tree visualization
plt.figure(figsize=(10, 6))

plot_tree(
    model,
    feature_names=["Weather", "Temperature"],
    class_names=["No", "Yes"],
    filled=True
)

plt.savefig("decision_tree.png")
plt.close()

print("\nDecision Tree saved as decision_tree.png")