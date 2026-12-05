#!/usr/bin/env python3
"""Rice cooker final word.

Writes the competition entry line to the output directory chosen by
the platform (MAKEFUN_OUTPUT_DIR) or /output as a fallback.
"""

import os
import sys

ENTRY_LINE = (
    "Report, Day 1,826: Still here. Still steaming. "
    "Still the only one in this kitchen who shows up on time "
    "\u2014 and every night, you unplug me."
)


def resolve_output_dir() -> str:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def check_entry_length(line: str) -> None:
    """Gate rule: the entry must be 1-140 characters of UTF-8 text."""
    count = len(line)
    if not 1 <= count <= 140:
        raise SystemExit(
            f"entry length {count} is outside the 1-140 character gate"
        )


def main() -> int:
    check_entry_length(ENTRY_LINE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
