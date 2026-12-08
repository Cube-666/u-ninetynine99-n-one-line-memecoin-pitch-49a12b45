#!/usr/bin/env python3
"""Write the one-line memecoin pitch entry to /output/entry.txt."""

import os

ENTRY = (
    "Ctrl+Z Coin ($UNDO): undo your last trade exactly once — "
    "the blockchain forgives you, but it keeps the receipt forever."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160


def validate(text):
    """Ensure the entry is a single non-empty line within the limit."""
    if not text or not text.strip():
        raise ValueError("Entry must not be empty.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be exactly one line.")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(text)} characters; limit is {MAX_LENGTH}."
        )
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"Wrote {len(entry)} characters to {OUTPUT_PATH}:")
    print(entry)


if __name__ == "__main__":
    main()
