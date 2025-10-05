import math
import re

COMMON_PASSWORDS = {
    "123456","password","123456789","12345678","12345","qwerty","abc123",
    "football","monkey","letmein","shadow","master","welcome","passw0rd"
}

SPECIAL_CHARS = r"!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~"

def score_password(pw: str):
    score = 0
    reasons = []

    length = len(pw)
    # length score (max 4 points)
    if length >= 12:
        score += 4
    elif length >= 10:
        score += 3
    elif length >= 8:
        score += 2
    elif length >= 6:
        score += 1
    else:
        score += 0
        reasons.append("Increase length to at least 8 characters.")

    # character classes
    has_lower = bool(re.search(r"[a-z]", pw))
    has_upper = bool(re.search(r"[A-Z]", pw))
    has_digit = bool(re.search(r"\d", pw))
    has_special = bool(re.search(rf"[{re.escape(SPECIAL_CHARS)}]", pw))

    score += has_lower + has_upper + has_digit + has_special  # up to 4 points

    charset = 0
    if has_lower: charset += 26
    if has_upper: charset += 26
    if has_digit: charset += 10
    if has_special: charset += len(SPECIAL_CHARS)
    if charset == 0:
        entropy = 0
    else:
        entropy = length * math.log2(charset)

    lower_pw = pw.lower()
    if lower_pw in COMMON_PASSWORDS:
        score = max(score - 4, 0)
        reasons.append("Your password is a commonly used password — avoid common words like 'password', '123456', etc.")

    if not has_upper:
        reasons.append("Add at least one uppercase letter.")
    if not has_lower:
        reasons.append("Add at least one lowercase letter.")
    if not has_digit:
        reasons.append("Add at least one digit.")
    if not has_special:
        reasons.append("Add at least one special character (e.g. !@#$%).")
    if length < 12:
        reasons.append("Make the password longer (12+ chars recommended).")
    if entropy < 40:
        reasons.append("Entropy is low — consider using more varied characters or a passphrase.")

    score = max(0, min(10, score))

    return {
        "score": score,
        "entropy": round(entropy, 1),
        "reasons": reasons,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special,
        "length": length
    }

def label_from_score(score):
    if score <= 2: return "Very Weak"
    if score <= 4: return "Weak"
    if score <= 6: return "Fair"
    if score <= 8: return "Strong"
    return "Very Strong"

def main():
    print("Password Strength Checker")
    pw = input("Enter your password: ").strip()
    if not pw:
        print("No password entered. Exiting.")
        return

    result = score_password(pw)
    label = label_from_score(result["score"])

    print("\nResult:")
    print(f" Length: {result['length']} chars")
    print(f" Has lower: {result['has_lower']}, upper: {result['has_upper']}, digit: {result['has_digit']}, special: {result['has_special']}")
    print(f" Estimated entropy: {result['entropy']} bits")
    print(f" Score (0–10): {result['score']} → {label}")

    if result["reasons"]:
        print("\nSuggestions to improve your password:")
        for r in result["reasons"]:
            print(" -", r)
    else:
        print("\n✅ Good job! Your password looks strong.")

if __name__ == "__main__":
    main()
