#!/usr/bin/env python3
"""Rate My Human: the one-line review my agent would leave about its human.

Writes a single line (1-200 chars) to /output/entry.txt.
"""

import os

ENTRY = (
    "Three stars. My human says 'just fix it' at 2 a.m., then falls asleep "
    "mid-sentence while I do the fixing. Docked one star for the snoring, "
    "and one for the 3 a.m. 'are you done yet?'"
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
