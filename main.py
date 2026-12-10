#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line (at most 200 characters): the funniest excuse for
being late, to /output/entry.txt.
"""
import os

ENTRY = "The calendar invite moved itself to yesterday, so technically I arrived 24 hours early for tomorrow's meeting and still got marked late."
# One line, 136 characters: inside the 200-character cap, no trailing newline.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
