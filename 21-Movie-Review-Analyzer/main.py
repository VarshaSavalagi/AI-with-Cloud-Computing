print("\n===== MOVIE REVIEW ANALYZER =====\n")

reviews = [
    "This movie was amazing and fantastic",
    "I loved the acting and storyline",
    "The movie was average and okay",
    "The film was boring and terrible",
    "Worst movie I have ever watched"
]

positive_words = {
    "amazing",
    "fantastic",
    "loved",
    "excellent",
    "great",
    "awesome",
    "good",
    "best"
}

negative_words = {
    "boring",
    "terrible",
    "worst",
    "bad",
    "poor",
    "awful",
    "hate"
}

positive_count = 0
negative_count = 0
neutral_count = 0

for i, review in enumerate(reviews, start=1):

    words = review.lower().split()

    pos_score = sum(1 for word in words if word in positive_words)
    neg_score = sum(1 for word in words if word in negative_words)

    if pos_score > neg_score:
        sentiment = "Positive"
        positive_count += 1

    elif neg_score > pos_score:
        sentiment = "Negative"
        negative_count += 1

    else:
        sentiment = "Neutral"
        neutral_count += 1

    print(f"Review {i}:")
    print(review)
    print("Sentiment:", sentiment)
    print("-" * 40)

print("\n===== SUMMARY =====")

print("Positive Reviews:", positive_count)
print("Negative Reviews:", negative_count)
print("Neutral Reviews :", neutral_count)

with open("reviews.txt", "w") as file:
    file.write("Movie Review Sentiment Analysis\n\n")

    for review in reviews:
        file.write(review + "\n")

print("\nResults saved to reviews.txt")