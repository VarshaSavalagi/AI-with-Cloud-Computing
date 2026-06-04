import re
from collections import Counter

print("\n===== NLP MINI APP - KEYWORD EXTRACTOR =====\n")

print("Enter your paragraph (type END on a new line when finished):\n")

lines = []

while True:
    line = input()

    if line.strip().upper() == "END":
        break

    lines.append(line)

text = " ".join(lines)

# Convert to lowercase
text = text.lower()

# Remove punctuation
text = re.sub(r"[^\w\s]", "", text)

# Stopwords
stopwords = {
    "a", "an", "the", "is", "am", "are",
    "was", "were", "to", "of", "in",
    "on", "for", "and", "or", "with",
    "this", "that", "it", "as", "at",
    "by", "from", "be", "been", "being",
    "have", "has", "had", "do", "does",
    "did", "will", "would", "can", "could"
}

# Tokenization
words = text.split()

# Remove stopwords
filtered_words = [
    word for word in words
    if word not in stopwords
]

# Count frequencies
word_counts = Counter(filtered_words)

# Top 5 keywords
top_keywords = word_counts.most_common(5)

print("\n===== ANALYSIS REPORT =====")

print(f"Total Words: {len(words)}")
print(f"Words After Cleaning: {len(filtered_words)}")

print("\n===== TOP 5 KEYWORDS =====\n")

for word, count in top_keywords:
    print(f"{word:<15} Frequency: {count}")

print("\nKeyword extraction completed successfully.")