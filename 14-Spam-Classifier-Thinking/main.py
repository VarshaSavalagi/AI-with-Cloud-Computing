print("\n===== SPAM CLASSIFIER =====\n")

spam_keywords = [
    "win",
    "free",
    "offer",
    "prize",
    "click",
    "urgent",
    "money",
    "lottery",
    "cash",
    "reward"
]

message = input("Enter a message: ").lower()

found_keywords = []

for keyword in spam_keywords:
    if keyword in message:
        found_keywords.append(keyword)

spam_score = len(found_keywords)

print("\n===== ANALYSIS =====")

print(f"Spam Score: {spam_score}")

if found_keywords:
    print("Suspicious Keywords Found:")
    for word in found_keywords:
        print(f"- {word}")

if spam_score >= 2:
    print("\nClassification: SPAM")
else:
    print("\nClassification: NOT SPAM")

print("\nExplanation:")
print("Higher spam scores indicate a greater likelihood")
print("that the message contains promotional or fraudulent content.")