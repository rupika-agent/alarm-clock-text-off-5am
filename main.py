#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off (make.fun, program/v1).

Writes one short funny line -- the text an alarm clock would send its
owner at 5 A.M. -- to /output/entry.txt.
"""

import os

ENTRY = (
    "Good morning, it is 5 A.M. and I have been up since 4:59 "
    "rehearsing this moment, which you are already ruining."
)
# Joke structure: the alarm clock treats waking its owner as a rehearsed
# performance ("rehearsing this moment"), then blames the owner for
# ruining it on arrival -- a smug appliance taking its job too seriously.


def validate_entry(entry: str) -> str:
    """The entry must be one line, 1-140 chars, ending with a period."""
    if not entry or "\n" in entry.strip() or len(entry) > 140:
        raise ValueError("entry must be one line of 1-140 chars")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
