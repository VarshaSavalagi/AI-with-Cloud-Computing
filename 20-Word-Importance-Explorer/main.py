from sklearn.feature_extraction.text import TfidfVectorizer

print("\n===== WORD IMPORTANCE EXPLORER (TF-IDF) =====\n")

documents = [
    "Artificial Intelligence is transforming healthcare through predictive analytics.",
    "Machine Learning helps detect diseases and improve patient care.",
    "Deep Learning models are widely used in image recognition.",
    "Natural Language Processing enables chatbots and virtual assistants.",
    "AI applications are changing healthcare and education industries."
]

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(documents)

feature_names = vectorizer.get_feature_names_out()

scores = tfidf_matrix.sum(axis=0)

word_scores = []

for word, score in zip(feature_names, scores.A1):
    word_scores.append((word, score))

word_scores.sort(key=lambda x: x[1], reverse=True)

print("Top 10 Important Keywords:\n")

for i, (word, score) in enumerate(word_scores[:10], start=1):
    print(f"{i}. {word:<15} TF-IDF Score: {score:.3f}")

with open("keywords_output.txt", "w") as file:
    file.write("Top Keywords using TF-IDF\n\n")

    for i, (word, score) in enumerate(word_scores[:10], start=1):
        file.write(f"{i}. {word} - {score:.3f}\n")

print("\nResults saved to keywords_output.txt")

print("\nExplanation:")
print("Higher TF-IDF scores indicate words that are more")
print("important and unique within the collection of documents.")