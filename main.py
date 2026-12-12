#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only.

The gate wants UTF-8 text of 1 to 200 characters; the line below
is 96 characters on a single line, newline included in the file.
"""

import os

ENTRY = (
    "My wallet called in sick the day after payday. "
    "It left one coin behind as a forwarding address."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
