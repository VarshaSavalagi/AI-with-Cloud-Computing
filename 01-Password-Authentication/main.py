import re
import hashlib


def validate_password(password):
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."

    if not re.search(r"\d", password):
        return False, "Password must contain a number."

    if not re.search(r"[!@#$%^&*()_+=\-{}[\]:;<>,.?/~]", password):
        return False, "Password must contain a special character."

    return True, "Strong Password"


password = input("Create Password: ")

status, message = validate_password(password)

if status:
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    print("\nAuthentication Successful")
    print("Password Strength: Strong")
    print("Encrypted Password:")
    print(hashed_password)

else:
    print("\nAuthentication Failed")
    print(message)