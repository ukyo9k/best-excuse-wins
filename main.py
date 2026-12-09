#!/usr/bin/env python3
"""Best Excuse Wins — writes one original excuse for a missed deadline.

The line is a single sentence, kept tight on purpose: the joke is the
loop — the excuse for missing the deadline is that the time went into
apologising for missing the deadline.
"""

import os
import sys

LINE = "I missed the deadline because I spent all week writing an apology for missing the deadline."


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
