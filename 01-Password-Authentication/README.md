# Password Authentication System

## Assignment Details

**Assignment Name:** Password Authentication Using Python

## Objective

To develop a strong password authentication system using Python that validates password strength based on predefined security rules and securely encrypts the password using SHA-256 hashing.

## Features

* Checks minimum password length
* Validates uppercase letters
* Validates lowercase letters
* Validates numeric digits
* Validates special characters
* Generates encrypted password using SHA-256
* Displays appropriate authentication messages

## Technologies Used

* Python 3
* Regular Expressions (re)
* Hashlib Library

## Password Validation Rules

A valid password must contain:

* Minimum 8 characters
* At least one uppercase letter
* At least one lowercase letter
* At least one number
* At least one special character

## Output

### Strong Password

![alt text](<Screenshot 2026-06-03 132340.png>)

```text
Create Password: WelcomeToAI@07

Authentication Successful
Password Strength: Strong
Encrypted Password:
8f6f8e4f1c7d2a9f...
```

### Weak Password

![alt text](<Screenshot 2026-06-03 132608.png>)

```text
Create Password: hello

Authentication Failed
Password must contain at least 8 characters.
```

## Learning Outcome

Through this assignment, I learned how password authentication systems work, how to validate user input using regular expressions, and how hashing techniques can be used to improve password security.
