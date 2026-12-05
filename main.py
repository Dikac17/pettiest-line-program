#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Pettiest Line a Program Ever Delivered".

Writes exactly one line -- the pettiest line a program ever delivered --
to /output/entry.txt.

Contract (grader gate):
  * Python 3.13, standard library only.
  * Deterministic, no network, no command-line arguments.
  * Output is a single line, at most 140 characters, with NO trailing
    newline, valid UTF-8.
  * /output is created if it does not exist yet.
  * The output file is chmod'ed 0644 explicitly after writing.
"""

import os
import sys

LINE = (
    "The alarm I switched off for Saturday went off at 6 a.m. anyway "
    "to wish me a productive weekend."
)

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if len(LINE) > MAX_LENGTH:
        raise SystemExit(
            f"line is {len(LINE)} characters, over the {MAX_LENGTH} limit"
        )
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
