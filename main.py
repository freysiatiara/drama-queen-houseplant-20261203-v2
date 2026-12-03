#!/usr/bin/env python3
"""Drama Queen Houseplant v2.

A houseplant keeps a diary of its neglect. The entry is one dramatic
line, written to the file the grader reads. Python standard library
only; no network, no third-party code.
"""

import os

LINE = "Day 4 without water. I ate my own lower leaves to survive and I am now legally a cannibal."
MAX_LEN = 140  # competition cap: entry must be 1-140 characters


def entry_path():
    """Pick the output file: an explicit path wins, then a base dir, then
    the competition default."""
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(name)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError("entry must be 1-140 characters")
    if not LINE.strip():
        raise ValueError("entry must not be blank")
    target = entry_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as out:
        out.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
