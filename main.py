"""A lift with standards.

Between six and seven I am taking a stand: my panel has been
licked once too often, and service resumes when I say so.
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 6 and 7 because the kid on 7 licked every one of "
    "my buttons again, and I refuse to deliver him until the taste wears off."
)


def validate(text):
    """Check the line keeps the premise, the grudge, and the payoff."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if not text.strip():
        raise ValueError("entry cannot be blank")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        raise ValueError("entry must not wear wrapping quotes")
    if text != text.strip():
        raise ValueError("entry must not carry edge whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces between words")
    if not text.endswith("."):
        raise ValueError("entry must close with a full stop")
    if not text.startswith("I stopped between 6 and 7"):
        raise ValueError("open in first person, stopped between floors")
    if "licked every one of my buttons" not in text:
        raise ValueError("keep the concrete petty detail")
    payoff = "refuse to deliver him until the taste wears off"
    if payoff not in text:
        raise ValueError("keep the refusal payoff")
    if text.index(payoff) < len(text) // 2:
        raise ValueError("payoff belongs in the back half")
    return text


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
