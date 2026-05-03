# Password Strength Checker

A Python security tool that analyzes a password against six security rules, assigns a strength score, and provides specific feedback on how to improve it.

## What it does
- Checks password length
- Verifies presence of uppercase and lowercase letters
- Detects numbers and special characters
- Flags commonly used passwords immediately
- Assigns a score out of 7 and rates the password as Weak, Moderate, or Strong
- Provides specific feedback on exactly what to improve

## Why I built it
Weak and commonly reused passwords are one of the leading causes of security breaches. This tool replicates the kind of credential validation logic used in authentication systems to help users understand what makes a password secure.

## Tech stack
- Python 3
- Built-in libraries only: `re`

## How to run it

1. Clone this repository

git clone https://github.com/KentrellZeigler/password-checker.git
cd password-checker

2. Run the checker

python3 password_checker.py

3. Enter a password when prompted

## Sample output

--- Password Strength Report ---
✓ Length is strong (12+ characters)
✓ Contains uppercase letters
✓ Contains lowercase letters
✓ Contains numbers
✓ Contains special characters
Score: 7/7
Strength: STRONG
--- Check Complete ---

## Author
Kentrell Zeigler  
[LinkedIn](https://www.linkedin.com/in/kentrell.zeigler) | [Portfolio](https://www.youtube.com/playlist?list=PLSJ9pQBYMJnCjqzSaE6GTfqEodK2FAhbi)