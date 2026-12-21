#!/usr/bin/env python3
"""Text From Dad — a make.fun bounty entry.

Writes a single dad reply (1-160 characters, one line, UTF-8) to
/output/entry.txt. An optional first argument overrides the output
path, which is handy for local testing.
"""

import os
import sys

ENTRY = (
    "Hi, this is Dad. It's 6:42 and I'm talking to the phone like "
    "it's an answering machine. Proud of you. Don't tell your mother "
    "I said it first. Beep."
)


def validate(entry: str) -> None:
    """Self-check the bounty format before writing anything."""
    assert 1 <= len(entry) <= 160, f"entry length {len(entry)} out of range"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    entry.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
