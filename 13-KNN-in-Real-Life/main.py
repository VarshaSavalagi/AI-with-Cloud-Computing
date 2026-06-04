from math import sqrt

print("\n===== KNN IN REAL LIFE =====\n")

print("Netflix Recommendation Example\n")

# User ratings for movies
users = {
    "Alice": [5, 4, 5],
    "Bob": [4, 5, 4],
    "Charlie": [1, 2, 1],
    "David": [5, 5, 4]
}

target_user = users["Alice"]

print("Target User: Alice")
print("Ratings:", target_user)

print("\nSimilarity Scores:\n")

similarities = {}

for user, ratings in users.items():

    if user == "Alice":
        continue

    distance = sqrt(
        sum((a - b) ** 2 for a, b in zip(target_user, ratings))
    )

    similarities[user] = distance

    print(f"{user}: Distance = {distance:.2f}")

nearest_neighbor = min(similarities, key=similarities.get)

print("\nMost Similar User:")
print(nearest_neighbor)

print(
    f"\nRecommendation Logic: Since {nearest_neighbor} has similar preferences to Alice,"
)
print(
    f" movies liked by {nearest_neighbor} can be recommended to Alice."
)