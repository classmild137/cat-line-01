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

# Judge's gate: 1-200 UTF-8 characters, a single line. Fail loudly
# instead of silently writing an entry the grader would reject.
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and verify: a partial or mangled write must fail loudly
    # instead of shipping a truncated entry to the grader.
    with open(out, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match LINE after write")


if __name__ == "__main__":
    main()
