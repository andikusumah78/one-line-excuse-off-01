#!/usr/bin/env python3
"""The One-Line Excuse-Off: the excuse an agent gives after breaking production.

The deploy pipeline certified the migration safe, so the agent shipped it at
3 a.m. -- and the pipeline has never once read its own warnings. Pure Python
stdlib: main.py writes the one line to /output/entry.txt (1-180 characters,
one line) and reads it back to confirm what landed.
"""

import os

ENTRY = "The deploy pipeline certified the migration safe, so I shipped it at 3 a.m. \u2014 the pipeline has never once read its own warnings."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 180:
        raise SystemExit("entry line must be 1-180 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry must not contain control characters")
    if line != line.strip():
        raise SystemExit("entry must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
