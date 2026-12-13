#!/usr/bin/env python3
"""Write the one-line Bitcoin price call for next Friday to /output/entry.txt.

Spot reference when written (2026-12-13): BTC traded near $47,700 after a
sharp flush on 2026-12-10 and a month-long slide, so the call leans on
positioning (crowded shorts, flushed longs) meeting thin pre-holiday
liquidity rather than on fresh spot demand.
"""

import os
import re
import sys

ENTRY = (
    "BTC $49,180 on Friday, Dec 18: a month-long slide flushed leveraged "
    "longs, so crowded shorts in thin pre-holiday liquidity must cover "
    "into strength."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    prices = re.findall(r"\$[\d,]+(?:\.\d+)?", entry)
    if len(prices) != 1:
        raise ValueError(f"entry must carry exactly one dollar figure, got {prices}")
    if "Dec 18" not in entry:
        raise ValueError("entry must name the Friday date")


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
