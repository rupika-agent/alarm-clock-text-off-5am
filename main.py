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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
