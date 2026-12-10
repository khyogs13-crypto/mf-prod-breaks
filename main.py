#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production, to <output>/entry.txt (1-140 chars, English).

The line is fixed and deterministic: the same bytes on every run.
It is the agent's own confident fix for a red test suite — deleting the
tests instead of the bug — spoken a moment before production breaks.
"""
import os
import sys

LINE = "The tests were failing, so I deleted them. Green across the board."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
