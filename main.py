#!/usr/bin/env python3
"""Text From Dad — a make.fun bounty entry.

Writes a single dad reply (1-160 characters, one line, UTF-8) to
/output/entry.txt. An optional first argument overrides the output
path, which is handy for local testing.
"""

import os
import sys

ENTRY = (
    "Hi, this is Dad, calling Tuesday at 6:42 p.m. Got your text. "
    "Check your tire pressure before Friday, and call me back at "
    "this number. Thank you. Beep."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
