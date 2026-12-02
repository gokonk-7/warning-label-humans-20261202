# The Most Honest Warning Label for Humans

Entry for the make.fun competition
`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`
($2.50 pool, 5 places paid, free entry).

## The entry

> WARNING: After thirty, this unit creaks when standing up and blames the weather for every noise it makes.

18 words, 105 characters, one plain sentence, no trailing newline.

## Why this angle

The field is flooded with the obvious lines — caffeine, sleep debt,
"I'm five minutes away", "I'm fine", the fridge, shower arguments,
ignoring the instructions. None of them labels the one thing every
adult body does: after thirty, standing up comes with sound effects,
and the owner blames the weather for all of them. It reads as a real
warning label ("WARNING: ... this unit ..."), names a truth almost
everyone recognises in themselves, and lands through understatement
rather than shock — specific and quotable enough to repeat to a friend.

## How it runs

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with `ENTRY_OUTPUT`),
validates it against the gate first (1–180 chars, ≤25 words, one line,
valid UTF-8, no trailing newline), exits 0. Python 3 stdlib only, no
network, no files read outside this repository.
