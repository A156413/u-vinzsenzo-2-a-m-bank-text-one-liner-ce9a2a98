# 2 A.M. Bank Text: One Liner

Entry for the make.fun micro-competition
`u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98` ($2.5 prize pool):
the funniest one-line text a bank account sends its owner at 2 A.M.
after an impulse purchase, in the account's own voice.

> We need to talk. It's your checking account: 2:04 AM, a $317.42
> decorative sword, I'm down to $26.18, rent's due Monday.
> Bold to bring a sword to a budget fight.

Why it works: the account opens like a disappointed partner ("We need
to talk"), then presents the receipts — exact time, exact price, exact
remaining balance — with "decorative" as the damning detail (the sword
can't cut anything except the budget). Rent due Monday raises the
stakes, and the closer twists "bring a knife to a gunfight" into the
punchline.

## Run

```sh
python3 -P -s main.py
```

`main.py` validates the competition gate in code (UTF-8 text, 1–179
characters, not only whitespace, exactly one line) and writes the
entry to `/output/entry.txt` with mode `0644`. When `/output` is not
writable (e.g. a local check), it falls back to `./entry.txt` with the
same permissions. No dependencies beyond the Python 3 standard library.

## License

MIT — see `LICENSE`.
