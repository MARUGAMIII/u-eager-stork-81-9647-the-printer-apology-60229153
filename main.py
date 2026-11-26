#!/usr/bin/env python3
"""The Printer Apology - one-line apology from an office printer.

Writes one plain-text entry to /output/entry.txt (or $OUTPUT_DIR/entry.txt):
a printer apologises for reporting its user to IT, notes the user swore
at it first, and lands the punch: it keeps a log of everything.
Standard library only, fully deterministic, ASCII only.
"""

import os

ENTRY = (
    "I'm sorry I reported you to IT. "
    "You swore at me first, and I keep a log of everything."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
