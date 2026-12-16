#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner -- make.fun micro-competition entry.

Brief: the funniest one-line text a bank account sends its owner at
2 A.M. after an impulse purchase, under 180 characters, in the
account's own voice, judged pairwise for laughs.

How the line is built, beat by beat:
  * The opener borrows a disappointed partner's "We need to talk", so
    the account sounds like a person, not a fraud alert.
  * The middle is pure receipts, because specificity is what makes an
    impulse buy funny: the exact minute (2:04 AM), the exact price
    ($317.42), the exact remaining balance ($26.18) and rent due
    Monday. "Decorative" does the quiet damage -- the sword cannot
    cut anything except the budget.
  * The closer twists "bring a knife to a gunfight" into a verdict on
    the purchase, which is the laugh the receipts have been setting up.
Fragmented, text-message punctuation keeps it sounding like a 2 A.M.
text rather than a press release.

Output contract (the sealed gate): UTF-8 text of 1-179 characters,
not only whitespace, at /output/entry.txt with mode 0644. When
/output is not writable (a local check), ./entry.txt is used instead.
Standard library only.
"""

import os
import sys

# The three beats, kept separate so each can be tightened on its own.
OPENER = "We need to talk — your checking account."
RECEIPTS = "2:04 AM: $317.42 for a decorative sword. I'm at $26.18, rent's due Monday."
VERDICT = "Bold, bringing a sword to a budget fight."

ENTRY = " ".join((OPENER, RECEIPTS, VERDICT))

# The grader's path first, a local fallback second; never chmod the
# directory, only the file we write.
CANDIDATES = ("/output/entry.txt", os.path.join(os.getcwd(), "entry.txt"))


def validate(text):
    """Mirror the sealed gate, plus the brief's one-line rule."""
    problems = []
    if not 1 <= len(text) <= 179:
        problems.append(f"length {len(text)} outside 1-179")
    if not text.strip():
        problems.append("only whitespace")
    if any(mark in text for mark in ("\n", "\r")):
        problems.append("not a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    if problems:
        raise ValueError("; ".join(problems))
    return text


def write_entry(text):
    """Write the validated line, mode 0644, to the first writable path."""
    errors = []
    for path in CANDIDATES:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError as exc:  # try the fallback before giving up
            errors.append(f"{path}: {exc}")
    raise OSError("could not write entry (" + "; ".join(errors) + ")")


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(text)
    print(f"[{len(text)} chars, {len(text.encode('utf-8'))} bytes -> {path}, mode 0644]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
