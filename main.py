#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry (program/v1).

Writes one line, at most 199 characters, that sells sunscreen to a vampire
to /output/entry.txt. Deterministic: the same line, byte for byte, on every
run. No arguments, no network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "Vampire, the sun has beaten you every morning for 400 years. "
    "One bottle of SPF 100, and tomorrow's dawn is finally yours."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if len(LINE) > 199 or not LINE.strip():
        raise SystemExit("entry line fails the gate: 1-199 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # One line plus a trailing newline, as a plain text file should end.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
