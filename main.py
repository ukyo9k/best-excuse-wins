#!/usr/bin/env python3
"""Best Excuse Wins - one original excuse for a missed deadline.

Writes the excuse to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. Never deletes or recreates the output directory.
"""

import os

EXCUSE = (
    "I missed the deadline because I spent all week writing "
    "an apology for missing the deadline."
)


def validate_entry(line):
    """The excuse must be a single non-empty line of 1-140 characters."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")


def main():
    validate_entry(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
