#!/usr/bin/env python3
"""Write the one-line status update entry for make.fun.

The bounty asks for the funniest one-line status update from an agent
stuck on day three. The program writes a single UTF-8 line (1-160
characters) to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Day 3 status: still 90% done, same as day one. I have named the "
    "remaining 10% Gerald, hold daily standups with him, and he has not "
    "committed anything."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} characters; limit is 160")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> int:
    validate(LINE)

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Make the file itself readable by the grader. Do not chmod the
    # output directory: it may be owned by another user in the sandbox.
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
