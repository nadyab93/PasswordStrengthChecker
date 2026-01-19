import re

common_passwords = ["123456", "password", "123456789", "qwerty", "abc123"]

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if password.lower() in common_passwords:
        return "Very Weak (Common password)"

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

print("Password Strength Checker")
password = input("Enter a password: ")
result = check_password_strength(password)
print("Password Strength:", result)
