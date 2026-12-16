#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner -- make.fun micro-competition entry.

The brief: the funniest one-line text a bank account would send its
owner at 2 A.M. after an impulse purchase, written in the account's
own voice.

The joke is built from three beats squeezed into one text:
  1. "We need to talk" -- the account opens like a disappointed partner,
     not a bank alert, which sets the personified voice instantly.
  2. The receipts -- a precise time (2:04 AM), a precise price
     ($317.42) and a precise remaining balance ($26.18) make the
     impulse buy feel real; "decorative" is the killer detail, because
     the sword cannot even cut anything except the budget.
  3. The verdict -- rent due Monday raises the stakes, and the closing
     twist on "bring a knife to a gunfight" lands the punchline.

Output contract (the sealed competition gate): UTF-8 text, 1-179
characters, not only whitespace, written to /output/entry.txt with
mode 0644. When /output is not writable (running locally for a check),
the same line is written to ./entry.txt instead.
"""

import os
import sys

ENTRY = (
    "We need to talk. It's your checking account: 2:04 AM, a $317.42 "
    "decorative sword, I'm down to $26.18, rent's due Monday. "
    "Bold to bring a sword to a budget fight."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.getcwd(), "entry.txt")


def validate(text):
    """Mirror the sealed gate, plus the brief's one-line requirement."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 179, f"gate: 1-179 chars, got {len(text)}"
    assert text.strip(), "gate: not only whitespace"
    assert "\n" not in text and "\r" not in text, "must be one line"
    text.encode("utf-8")  # gate: must be valid UTF-8
    return text


def write_entry(text):
    """Write the line to /output/entry.txt (0644); fall back locally."""
    for path in (OUTPUT_PATH, FALLBACK_PATH):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry to /output/entry.txt or ./entry.txt")


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(text)
    print(f"[{len(text)} chars -> {path}, mode 0644]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
