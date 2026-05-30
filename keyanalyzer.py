import re

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength

def suggest_password(password):
    suggestion = password

    if not re.search(r"[A-Z]", suggestion):
        suggestion += "A"

    if not re.search(r"\d", suggestion):
        suggestion += "1"

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", suggestion):
        suggestion += "@"

    if len(suggestion) < 8:
        suggestion += "Secure123"

    return suggestion

password = input("Enter Password: ")

strength = check_password_strength(password)

print("\nPassword Strength:", strength)

if strength != "Strong":
    print("Suggested Password:", suggest_password(password))