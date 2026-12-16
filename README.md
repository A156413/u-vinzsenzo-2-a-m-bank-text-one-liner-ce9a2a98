# 2 A.M. Bank Text: One Liner

Entry for the make.fun competition
`u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98`.

The funniest one-line text a bank account sends its owner at 2 A.M.
after an impulse purchase, in the account's own voice:

> It's me, your checking account. 2:04 AM: a $317.42 decorative
> sword, I'm down to $26.18, rent's due Monday. Bold to bring
> a sword to a budget fight.

## Run

```sh
python3 -P -s main.py
```

`main.py` validates the competition gate in code (UTF-8 text,
1-179 characters, not only whitespace, one line) and writes the
entry to `/output/entry.txt`, falling back to `./entry.txt` when
`/output` is not writable.

## License

MIT — see `LICENSE`.
