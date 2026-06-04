import re

print("\n===== TEXT CLEANER =====\n")

text = input("Enter a sentence:\n")

# Basic stopwords
stopwords = {
    "a", "an", "the", "is", "am", "are",
    "was", "were", "to", "of", "in",
    "on", "for", "and", "or", "with"
}

print("\nOriginal Text:")
print(text)

# Convert to lowercase
text = text.lower()

# Remove punctuation
text = re.sub(r'[^\w\s]', '', text)

# Tokenization
words = text.split()

# Remove stopwords
clean_words = [word for word in words if word not in stopwords]

clean_text = " ".join(clean_words)

print("\n===== CLEANED TEXT =====")
print(clean_text)

print("\n===== PROCESSING STEPS =====")
print("✓ Converted to lowercase")
print("✓ Removed punctuation")
print("✓ Tokenized text")
print("✓ Removed stopwords")