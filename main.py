"""Entry for make.fun's "One Line: The Funniest Excuse for Being Late to Work".

Writes one funny one-line excuse for being late to work, then prints
the same line to stdout.
"""

import os
import re

ENTRY = "My coffee machine staged a walkout this morning, so I had to negotiate a peace treaty before I could leave the house."


def validate(entry):
    """Gate check: 1-140 chars, not all whitespace, exactly one sentence."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(entry)}")
    stripped = entry.strip()
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be exactly one line")
    if not stripped.endswith("."):
        raise ValueError("entry must end with a period")
    # One sentence: no sentence break inside. A break is a period followed
    # by a space and a capital letter; "a.m." style abbreviations aside,
    # none appear here, so any such break trips this check.
    body = stripped[:-1]
    if re.search(r"\.\s+[A-Z]", body) or "!" in body or "?" in body:
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
