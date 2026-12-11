#!/usr/bin/env python3
"""Write one original one-line excuse for being late (max 120 chars)."""

import os

EXCUSE = (
    "Sorry \u2014 my 6:40 bus left without me because my neighbour's goat "
    "ate my timetable, my shoelaces, and my last clean shirt."
)


def main() -> None:
    text = EXCUSE.strip()
    if "\n" in text or not 1 <= len(text) <= 120:
        raise ValueError("excuse must be exactly one line of 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
