# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 1
# Question: 1.2

import re


def audit(text, password):
    words = re.findall(r"\b[\w]+(?:['’-][\w]+)*\b", text)
    sentences = [part for part in re.split(r"[.!?]+", text) if part.strip()]
    print("Words:", len(words), "| Sentences:", len(sentences))
    counts = {"uppercase": 0, "lowercase": 0, "digits": 0, "symbols": 0, "spaces": 0}
    for ch in text:
        if ch.isupper():
            counts["uppercase"] += 1
        elif ch.islower():
            counts["lowercase"] += 1
        elif ch.isdigit():
            counts["digits"] += 1
        elif ch.isspace():
            counts["spaces"] += 1
        elif not ch.isalpha():
            counts["symbols"] += 1
    print("Characters:", counts)
    print("Palindromes:", [word for word in words if len(word) > 1 and word.lower() == word.lower()[::-1]])
    print("Reversed words:", " ".join(word[::-1] for word in words))

    def hide_email(match):
        name, domain = match.group().split("@", 1)
        return name[:1] + "*" * (len(name) - 1) + "@" + domain

    masked = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", hide_email, text)
    masked = re.sub(r"(?<!\d)\d{10}(?!\d)", lambda m: "*" * 6 + m.group()[-4:], masked)
    print("Masked preview:", masked)

    rules = {
        "At least 10 characters": len(password) >= 10,
        "Uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No whitespace": not any(c.isspace() for c in password),
    }
    for rule, passed in rules.items():
        print(f"{rule}: {'pass' if passed else 'fail'}")
    print(f"Strength score: {sum(rules.values())}/5")


if __name__ == "__main__":
    audit(input("Enter a paragraph: "), input("Enter a sample password: "))
