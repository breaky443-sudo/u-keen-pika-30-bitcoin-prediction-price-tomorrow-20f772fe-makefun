#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes a single short Bitcoin price forecast for the close of the day
after entries close (6 December 2026) to /output/entry.txt.

The forecast is a fixed, hand-written text: the program performs no
network access and no computation at run time, it simply records the
call the author made from the market facts of 4 December 2026.
"""

import os

ENTRY = (
    "Bitcoin closes December 6 at $53,250. "
    "Dec 4 low $50,091 held $50,000 on $109B volume; the NSA "
    "quantum warning never named Bitcoin \u2014 fear, not a broken thesis. "
    "Oversold bounce retraces past the Dec 4 open of $53,065. "
    "Wrong if it closes under $50,000; then $47,500."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
