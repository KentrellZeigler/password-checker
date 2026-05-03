import re

password = input("Enter a password to check: ")

length = len(password)
feedback = []
score = 0

if length >= 12:
    score += 2
    feedback.append("✓ Length is strong. (12+ characters)")
elif length >= 8:
    score +=1
    feedback.append("✓ Length is acceptable (8+ characters)")
else:
    feedback.append("✗ Password is too short (use at least 8 characters)")

if re.search(r"[A-Z]", password):
    score +=1
    feedback.append("✓ Contains uppercase letters")
else:
    feedback.append("✗ Add at least one uppercase letter")

if re.search(r"[a-z]", password):
    score +=1
    feedback.append("✓ Contains lowercase letters")
else:
    feedback.append("✗ Add at least one lowercase letter")

if re.search(r"[0-9]", password):
    score +=1
    feedback.append("✓ Contains numbers")
else:
    feedback.append("✗ Add at least one number ")

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score +=2
    feedback.append("✓ Contains special characters")
else:
    feedback.append("x Add at least one special character (!@#$%^&*)")


common = ["password", "123456", "qwerty", "abc123", "letmein", "welcome", "monkey"]
if password.lower() in common:
    score = 0
    feedback.append("x This is commonly used password - change it immediately!")

print("\n--- Password Strength Report ---\n")

for item in feedback:
    print(item)

print(f"\nScore: {score}/7")

if score >= 6:
    print("Strength: STRONG")
elif score >= 3:
    print("Strenght: MODERATE")
else:
    print("Strength: WEAK")

print("\n--- Check Complete ---\n")