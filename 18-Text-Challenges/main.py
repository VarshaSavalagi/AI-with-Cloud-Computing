import re

print("\n===== TEXT CHALLENGES ANALYZER =====\n")

sentences = [
    "Hiiiii broooo 😂😂 how r u??",
    "OMG!!! this movie is sooo gud 😍",
    "Cant waittt for the weekend 😎",
    "LOL that was amazng 😂",
    "Plz send me the notes ASAP 🙏",
    "Thnks alottt bro 😊",
    "I luv this phonee ❤️",
    "Gud mrng everyone ☀️",
    "This food is yummmyyy 😋",
    "Wht are you doinggg?"
]

slang_words = ["bro", "omg", "lol", "plz", "luv", "asap", "gud"]
emoji_pattern = r'[^\w\s,]'

total_slang = 0
total_emojis = 0

for i, sentence in enumerate(sentences, start=1):

    words = sentence.lower().split()

    slang_found = [word for word in words if word.strip("!?.,") in slang_words]

    emojis_found = re.findall(emoji_pattern, sentence)

    total_slang += len(slang_found)
    total_emojis += len(emojis_found)

    print(f"\nSentence {i}:")
    print(sentence)

    print("Slang Found:", slang_found if slang_found else "None")

    print("Emoji Count:", len(emojis_found))

print("\n===== SUMMARY =====")

print("Total Sentences:", len(sentences))
print("Total Slang Words:", total_slang)
print("Total Emojis:", total_emojis)

print("\nRequired NLP Preprocessing:")

steps = [
    "Convert text to lowercase",
    "Remove punctuation",
    "Remove emojis",
    "Correct spelling mistakes",
    "Expand slang words",
    "Remove stopwords",
    "Tokenization"
]

for step in steps:
    print(f"- {step}")