#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — deterministic entry writer.

Writes a single original office joke (one line, <=200 chars) to
/output/entry.txt. No network, no randomness, no time dependence:
the same bytes come out on every run.
"""

import hashlib
import os
import sys

ENTRY = "I asked IT for a second monitor and got a second manager instead \u2014 both just watch me work."

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Self-validation gate: the sealed scorer's rules, checked locally."""
    if not (1 <= len(entry) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back check: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    print("sha256:", hashlib.sha256(ENTRY.encode("utf-8")).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
