#!/usr/bin/env python3
"""Write one elevator's excuse for stopping between floors.

The machine is not broken. It is holding a grudge against the kid on
floor 7, whose hobby is licking every button on the panel, and it has
decided that nobody travels until that taste wears off.
"""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 6 and 7 because the kid on 7 licked every one "
    "of my buttons again, and I refuse to deliver him until the taste "
    "wears off."
)


def validate(text: str) -> str:
    """Check the elevator's excuse against this contest's gate."""
    if not isinstance(text, str):
        raise TypeError("an elevator explains itself in text, not objects")
    if "\n" in text or "\r" in text:
        raise ValueError("one line only: the excuse fits between two floors")
    if not 1 <= len(text) <= 160:
        raise ValueError("the gate allows at most 160 characters")
    if not text.strip():
        raise ValueError("silence is not an excuse, even for an elevator")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    if not text.startswith("I stopped between 6 and 7"):
        raise ValueError("the elevator must own where it stopped, first person")
    if "licked every one of my buttons" not in text:
        raise ValueError("the petty detail is the kid licking the buttons")
    if not text.endswith("until the taste wears off."):
        raise ValueError("the punchline lands late: the taste has to wear off")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
