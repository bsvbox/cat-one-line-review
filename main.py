#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the review a cat would write about its human's life choices
to /output/entry.txt: exactly one line, at most 199 characters.

The line is pure fiction in a generic cat's voice. No real cat, no
real person, no personal fact behind it: just a cat watching its
human sell its sleep for money, then spend that money on
subscriptions it never opens, and still daring to call the cat lazy.
"""

from pathlib import Path

REVIEW = (
    "My human works till 3 a.m. to pay for subscriptions he never opens, "
    "then calls me lazy for sleeping sixteen hours a day."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    line = REVIEW.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, must be 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
