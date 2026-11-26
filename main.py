#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun entry.

Writes the winning one-liner to /output/entry.txt.
"""

import os

LINE = "Weight limit 630 kilos. You six are 629. One sneeze and we are all walking down from floor 41."


def main():
    # The bounty caps the entry at 120 characters; refuse to write
    # anything over the limit rather than submit an invalid entry.
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, limit is 120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
