# Spam Classifier Thinking

## Assignment Details

**Assignment Name:** Spam Classifier Thinking  

---

## Objective

To design and implement a simple spam detection system that analyzes message content and classifies messages as Spam or Not Spam.

---

## Technologies Used

- Python 3

---

## Project Description

This project simulates a basic spam detection system similar to those used in email platforms.

The classifier:

- Accepts a user message
- Detects suspicious keywords
- Calculates a spam score
- Classifies the message

---

## Spam Detection Features

The system checks for:

- Win
- Free
- Offer
- Prize
- Click
- Urgent
- Money
- Lottery
- Cash
- Reward

These words are commonly found in spam messages.

---

## Classification Logic

### Spam

A message is classified as Spam if:

```text
Spam Score >= 2
```

### Not Spam

A message is classified as Not Spam if:

```text
Spam Score < 2
```

---

## Sample Input

```text
WIN a FREE prize now! Click here to claim your reward.
```

---

## Sample Output

```text
Spam Score: 5

Suspicious Keywords Found:
- win
- free
- prize
- click
- reward

Classification: SPAM
```

---

## Program Output

![alt text](<Screenshot 2026-06-03 233227.png>)

---

## Learning Outcome

Through this assignment, I learned:

- Basic concepts of spam detection
- Keyword-based text classification
- How NLP systems analyze text
- Feature extraction from messages
- Real-world applications of spam filtering

---

## Real-World Applications

- Email Spam Detection
- SMS Fraud Detection
- Social Media Content Filtering
- Phishing Prevention
- Cybersecurity Systems

---

## Conclusion

Spam classification is an important Natural Language Processing (NLP) application. By identifying suspicious keywords and patterns, automated systems can protect users from unwanted, fraudulent, or malicious messages.