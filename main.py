#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner entry.

Writes one text message, in the bank account's own voice, to
/output/entry.txt (the competition gate: UTF-8, 1-179 characters,
not only whitespace). Falls back to a local entry.txt when /output
is not writable, so the program can be run and checked anywhere.
"""

import os
import sys

# Final polish: "decorative" makes the impulse buy absurd, and
# "I'm down to" keeps the account personified throughout.
ENTRY = (
    "It's me, your checking account. 2:04 AM: a $317.42 decorative "
    "sword, I'm down to $26.18, rent's due Monday. Bold to bring "
    "a sword to a budget fight."
)


def validate(text):
    """Mirror the sealed gate, plus the one-line requirement."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 179, f"gate: 1-179 chars, got {len(text)}"
    assert text.strip(), "gate: not only whitespace"
    assert "\n" not in text and "\r" not in text, "must be one line"
    text.encode("utf-8")  # gate: UTF-8
    return text


def write_entry(text):
    """Write to /output/entry.txt; fall back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(text)
    print(f"[{len(text)} chars -> {path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
