"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.2 - Text Forensics & Password Policy Auditor
"""

import re
import string


def mask_sensitive_tokens(text: str) -> str:
    """Mask email addresses and 10-digit phone numbers using slicing."""
    def mask_email(match: re.Match) -> str:
        email = match.group(0)
        local, domain = email.split("@", 1)
        if len(local) <= 2:
            masked_local = local[0] + "*"
        else:
            masked_local = local[:2] + "*" * (len(local) - 2)
        return f"{masked_local}@{domain}"

    def mask_phone(match: re.Match) -> str:
        phone = match.group(0)
        return "*" * (len(phone) - 4) + phone[-4:]

    masked = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", mask_email, text)
    masked = re.sub(r"\b\d{10}\b", mask_phone, masked)
    return masked


def analyze_paragraph(paragraph: str) -> None:
    """Generate a full text forensics report using string slicing and methods."""
    words = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper_cnt = sum(1 for ch in paragraph if ch.isupper())
    lower_cnt = sum(1 for ch in paragraph if ch.islower())
    digit_cnt = sum(1 for ch in paragraph if ch.isdigit())
    space_cnt = sum(1 for ch in paragraph if ch.isspace())
    special_cnt = len(paragraph) - (upper_cnt + lower_cnt + digit_cnt + space_cnt)

    cleaned_words = [w.strip(string.punctuation) for w in words]
    palindromes = [
        w for w in cleaned_words
        if len(w) > 1 and w.lower() == w.lower()[::-1]
    ]
    reversed_words = [w[::-1] for w in words]
    masked_preview = mask_sensitive_tokens(paragraph)

    print("\n" + "=" * 60)
    print("                  TEXT FORENSICS REPORT")
    print("=" * 60)
    print(f"Word Count      : {len(words)}")
    print(f"Sentence Count  : {len(sentences)}")
    print(f"Total Characters: {len(paragraph)}")
    print("Character Breakdown:")
    print(f"  - Uppercase      : {upper_cnt}")
    print(f"  - Lowercase      : {lower_cnt}")
    print(f"  - Digits         : {digit_cnt}")
    print(f"  - Spaces         : {space_cnt}")
    print(f"  - Special Symbols: {special_cnt}")
    print(f"Palindrome Words: {palindromes if palindromes else 'None found'}")
    print(f"Reversed Words  : {' '.join(reversed_words)}")
    print(f"Masked Preview  : {masked_preview}")


def audit_password(password: str) -> None:
    """Evaluate password against 5 security rules and output a score out of 5."""
    rules = {
        "Length >= 10 characters": len(password) >= 10,
        "Contains mixed case (upper & lower)": (
            any(ch.isupper() for ch in password) and any(ch.islower() for ch in password)
        ),
        "Contains at least one digit": any(ch.isdigit() for ch in password),
        "Contains at least one special symbol": any(ch in string.punctuation for ch in password),
        "Contains no whitespace": not any(ch.isspace() for ch in password),
    }

    score = sum(1 for passed in rules.values() if passed)
    if score == 5:
        verdict = "Strong"
    elif score >= 3:
        verdict = "Moderate"
    else:
        verdict = "Weak"

    print("\n" + "=" * 60)
    print("                PASSWORD POLICY AUDIT")
    print("=" * 60)
    for rule, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {rule}")
    print(f"\nStrength Score  : {score} / 5 ({verdict})")


def main() -> None:
    print("=" * 60)
    print("   UNIT 1.2: TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("=" * 60)

    paragraph = input("Enter a multi-word paragraph (or press Enter for sample): ").strip()
    if not paragraph:
        paragraph = (
            "Madam Anna sent level updates to krishna.bohare@risu.edu.in! "
            "Call 9876543210 for radar stats and civic logs."
        )
        print(f"Using sample paragraph: {paragraph}")

    password = input("Enter a candidate password (or press Enter for sample): ")
    if not password:
        password = "Cyber@2026Sec"
        print(f"Using sample password: {password}")

    analyze_paragraph(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()
