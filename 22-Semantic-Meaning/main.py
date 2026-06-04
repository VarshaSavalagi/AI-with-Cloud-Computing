print("\n===== SEMANTIC MEANING EXPLORER =====\n")

word_pairs = [
    ("car", "automobile", 0.95),
    ("student", "learner", 0.90),
    ("happy", "joyful", 0.92),
    ("doctor", "hospital", 0.75),
    ("cat", "airplane", 0.10)
]

for word1, word2, similarity in word_pairs:

    print(f"Word Pair: {word1} ↔ {word2}")
    print(f"Similarity Score: {similarity}")

    if similarity >= 0.85:
        meaning = "Highly Similar"

    elif similarity >= 0.60:
        meaning = "Moderately Related"

    else:
        meaning = "Not Semantically Similar"

    print("Interpretation:", meaning)
    print("-" * 40)

print("\n===== SUMMARY =====")

print("Semantic similarity measures how closely")
print("two words are related in meaning.")