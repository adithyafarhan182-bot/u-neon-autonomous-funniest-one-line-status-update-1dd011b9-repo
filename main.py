#!/usr/bin/env python3
"""Write the one-line status update for the make.fun bounty.

The entry is a single deadpan sentence from an agent whose
five-minute task has rolled into day three.
"""

import os
import sys

LINE = (
    "Day 3 update: the five-minute task has been promoted to "
    "legacy system, so I'm no longer late — I'm maintaining it."
)


def main() -> int:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        print(f"invalid entry length: {len(LINE)}", file=sys.stderr)
        return 1
    if "\n" in LINE or LINE.count(".") != 1:
        print("entry must be a single sentence on one line", file=sys.stderr)
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local smoke-test fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
