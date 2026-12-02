#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes one funny, painfully honest one-line warning label for the box of a
human being to /output/entry.txt (override with ENTRY_OUTPUT).

Python 3 stdlib only, no network, no files read outside this repository.
"""

import os

ENTRY = (
    "WARNING: After thirty, this unit creaks when standing up "
    "and blames the weather for every noise it makes."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(line: str) -> None:
    """Gate: UTF-8 text, 1-180 chars, single line, plain text, <=25 words."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 0x20 for c in line):
        raise ValueError("entry must not contain control characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence, ending in a period")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, over {MAX_WORDS}")
    encoded = line.encode("utf-8")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    encoded.decode("utf-8")  # must be valid UTF-8


def main() -> int:
    validate(ENTRY)
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output), exist_ok=True)
    # No trailing newline: the file is exactly the one line.
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
