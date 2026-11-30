#!/usr/bin/env python3
"""Washing-machine one-liner entry.

Writes the machine's funniest line to /output/entry.txt.
Deterministic, standard library only.
"""
import sys
from pathlib import Path

LINE = (
    "There's a coin in my drum from 2017. It's my retirement fund. "
    "Touch it and I walk \u2014 well, I vibrate menacingly across the floor."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the line and nothing else.
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
