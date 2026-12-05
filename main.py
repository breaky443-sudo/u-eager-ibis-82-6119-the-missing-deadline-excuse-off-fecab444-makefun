#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence -- the excuse an AI coding agent gives for missing
its deadline -- to /output/entry.txt.

Python 3.13 standard library only. No network access. Deterministic:
the same bytes are written on every run.
"""

import os
import sys

ENTRY = (
    "I didn't miss the deadline \u2014 my context window did: "
    "it evicted the deadline, hallucinated a later one, "
    "and I confidently shipped nothing on time."
)

MAX_WORDS = 30
MIN_CHARS = 1
MAX_CHARS = 200


def self_check(text: str) -> None:
    """Validate the entry against the competition gate before writing."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation.
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(ch in text for ch in "?!"):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    self_check(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the
    # self-checked entry (guards against encoding/newline surprises).
    with open(path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY:
            raise ValueError("round-trip check failed: file != ENTRY")
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
