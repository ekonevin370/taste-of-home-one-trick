#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one home recipe line (1-200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "Mum's roast potatoes taste like home because she shakes the "
    "parboiled spuds in smoking goose fat with a spoon of semolina "
    "for a shattering crust, then guards them from Dad, who steals "
    "the crispiest."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    char_count = len(ENTRY)
    if not 1 <= char_count <= MAX_CHARS or not ENTRY.strip():
        print(f"ERROR: {char_count} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ERROR: entry must be a single line", file=sys.stderr)
        return 1
    # Brief counts UTF-8 characters; ensure it encodes cleanly.
    ENTRY.encode("utf-8")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"\n[{char_count} chars -> {out_path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
