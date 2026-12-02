#!/usr/bin/env python3
"""THE EIGHTH DAY — a final boss name for make.fun.

The program writes one boss name (15 characters, three words) to
/output/entry.txt: the name of a video game's final boss and nothing
else. The name is a constant, so every run writes byte-identical text.

Why this name: creation took six days and rest took the seventh, so an
eighth day is a day that should not exist — the day the world ends.
Spoken aloud it lands like a title card over the last encounter: short,
heavy, and easy to remember days later. It is not a blend of familiar
fantasy name parts; it is an ordinary phrase turned into a threat.

Pure standard library only.
"""

import os
import sys

# The entry: one original final boss name, three words, nothing else.
BOSS_NAME = "The Eighth Day"

MAX_CHARS = 60
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = " ".join(BOSS_NAME.split())
    if not text or len(text) > MAX_CHARS:
        print(
            f"boss name is {len(text)} chars; must be 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output: write beside the program.
        os.makedirs("output", exist_ok=True)
        with open(
            os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline=""
        ) as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
