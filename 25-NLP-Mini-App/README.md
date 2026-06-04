# NLP Mini App – Keyword Extractor

## Assignment Details

**Assignment Name:** NLP Mini App  

---

## Objective

To build a simple Natural Language Processing (NLP) application that extracts the most important keywords from a user-provided paragraph.

---

## Technologies Used

- Python 3
- Regular Expressions (re)
- Collections Counter

---

## Project Description

This project performs basic keyword extraction by analyzing text entered by the user.

The application:

- Accepts multiple lines of text
- Cleans and preprocesses the text
- Removes common stopwords
- Calculates word frequencies
- Displays the top keywords

Keyword extraction is a common NLP task used in search engines, document analysis, and text summarization.

---

## Features

- Multi-line text input
- Lowercase conversion
- Punctuation removal
- Stopword removal
- Word frequency analysis
- Top 5 keyword extraction

---

## Workflow

### Step 1

Enter a paragraph or multiple lines of text.

### Step 2

Type:

```text
END
```

to finish input.

### Step 3

The program processes the text and identifies the most important keywords.

---

## Sample Input

```text
Artificial Intelligence is transforming healthcare.
Artificial Intelligence helps doctors predict diseases.
Healthcare systems use AI for better patient care.
END
```

---

## Sample Output

```text
===== ANALYSIS REPORT =====

Total Words: 14
Words After Cleaning: 11

===== TOP 5 KEYWORDS =====

artificial      Frequency: 2
intelligence    Frequency: 2
healthcare      Frequency: 2
helps           Frequency: 1
doctors         Frequency: 1

Keyword extraction completed successfully.
```

---

## Tasks Performed

1. Accepted multi-line user input.
2. Converted text to lowercase.
3. Removed punctuation.
4. Tokenized the text into words.
5. Removed stopwords.
6. Counted word frequencies.
7. Identified the top 5 keywords.

---

## Learning Outcome

Through this assignment, I learned:

- Text preprocessing techniques
- Stopword removal
- Tokenization
- Frequency-based keyword extraction
- Basic NLP workflow

---

## Real-World Applications

- Search Engines
- Chatbots
- Document Summarization
- Resume Screening
- Recommendation Systems
- Content Analysis

---

## Project Structure

```text
25-NLP-Mini-App
│
├── main.py
├── README.md
└── output.png
```

---

## Program Output


![alt text](<Screenshot 2026-06-04 123547.png>)

---

## Conclusion

Keyword extraction is one of the fundamental tasks in Natural Language Processing. By preprocessing text and analyzing word frequencies, important information can be identified quickly and efficiently. This project demonstrates the basic workflow used in many real-world NLP applications.