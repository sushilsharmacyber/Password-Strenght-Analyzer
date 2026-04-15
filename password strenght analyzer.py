import re
import random
import string
import hashlib
import os

# File to store old passwords (hashed)
PASSWORD_DB = "passwords.txt"

# Common weak passwords list
common_passwords = ["123456", "password", "12345678", "qwerty", "abc123", "sushil123"]

# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Check if password was used before
def is_reused(password):
    if not os.path.exists(PASSWORD_DB):
        return False

    with open(PASSWORD_DB, "r") as f:
        stored = f.read().splitlines()

    return hash_password(password) in stored

# Save password to database
def save_password(password):
    with open(PASSWORD_DB, "a") as f:
        f.write(hash_password(password) + "\n")

# Password strength checker
def check_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # Complexity checks
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Common password check
    if password in common_passwords:
        print("❌ This is a commonly used weak password!")
        score = 0

    # Reuse check
    if is_reused(password):
        print("⚠️ Password was used before!")
        score -= 1

    return score

# Suggest strong password
def suggest_password():
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(12))

# Main program
def main():
    password = input("Enter your password: ")

    strength = check_strength(password)

    print("\nPassword Strength Score:", strength)

    if strength <= 2:
        print("Weak Password ❌")
        print("Suggested Strong Password:", suggest_password())

    elif 3 <= strength <= 4:
        print("Moderate Password ⚠️")
        print("Consider adding symbols or increasing length.")

    else:
        print("Strong Password ✅")

    # Save password if strong
    if strength >= 4:
        save_password(password)
        print("Password saved securely (hashed).")

# Run program
if __name__ == "__main__":
    main()