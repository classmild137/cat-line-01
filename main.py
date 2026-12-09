#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one original line describing a cat to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network.
"""
import os
import sys

LINE = (
    "My tabby wakes me at 4 a.m. by sitting on my face, steals my chair "
    "the moment I stand, and guards the dead ficus like it still owes him rent."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
