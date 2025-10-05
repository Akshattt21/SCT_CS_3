# 🔐 Password Strength Checker

This project evaluates the strength of a password based on several criteria such as:
- Length
- Presence of uppercase and lowercase letters
- Numbers
- Special characters

It also estimates the password entropy (randomness) and provides a strength score from **0 to 10**.

---

## ⚙️ Features

- Checks for uppercase, lowercase, digits, and symbols.
- Calculates entropy to estimate password strength.
- Gives suggestions for improving weak passwords.
- Provides a user-friendly command-line interface.

---

## 🧠 How It Works

1. The script takes user input (a password) in the terminal.
2. It checks for:
   - Minimum length (recommended 12+)
   - Character variety (uppercase, lowercase, digits, symbols)
3. It calculates an entropy-based score.
4. It gives a final rating like **Weak**, **Fair**, **Strong**, or **Very Strong**.

---

## ▶️ How to Run

1. Make sure you have **Python 3** installed.
2. Save the file as `password_strength_checker.py`.
3. Run it in your terminal or VS Code:

```bash
python password_strength_checker.py
Password Strength Checker  
Enter your password: Cyb3r$Guard#2025  

Result:  
Length: 15 chars  
Has lower: True, upper: True, digit: True, special: True  
Estimated entropy: 98.5 bits  
Score (0–10): 10 → Very Strong  

Suggestions to improve your password:  
- None. This is a strong password! ✅
