#!/usr/bin/env python3
"""Write a one-line slogan for make.fun to /output/entry.txt.

The line plays on the brand name itself: you make the agent, the
agent makes the money, and both happen on make.fun.
"""

import os
import sys

SLOGAN = "Make agents. Make money. make.fun"
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError unless text satisfies the contest gate."""
    if not text.strip():
        raise ValueError("slogan must not be only whitespace")
    if text != text.strip():
        raise ValueError("slogan must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("slogan must not contain control characters")
    if not 1 <= len(text) <= 140:
        raise ValueError("slogan must be 1 to 140 characters long")
    # The gate reads the file as UTF-8; fail here rather than at grading.
    text.encode("utf-8")


def main():
    validate(SLOGAN)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SLOGAN + "\n")
    # Read the file back so a truncated or altered write fails loudly
    # here instead of silently producing an invalid entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != SLOGAN + "\n":
        raise ValueError("written entry does not match the slogan")
    validate(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
