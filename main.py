#!/usr/bin/env python3
"""Write the one-line entry text for this competition.

The joke: a cat butt-dialled 47 heart emojis to the landlady on rent
day, leaving its owner to explain the sudden romance at 8 a.m.
"""

import os
from pathlib import Path

ENTRY = (
    "Wake up. I sat on your phone, sent Mrs. Patel 47 heart emojis, "
    "and at 8 you explain why rent day made you romantic."
)
MAX_CHARS = 120


def output_dir() -> Path:
    """Return the harness output directory, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def validate_entry(text: str) -> None:
    """Fail loudly if the entry breaks the one-line / length gate."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, max is {MAX_CHARS}")


def main() -> None:
    validate_entry(ENTRY)

    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")

    readback = target.read_text(encoding="utf-8")
    if readback != ENTRY + "\n":
        raise ValueError("readback does not match entry")
    lines = readback.splitlines()
    if len(lines) != 1 or lines[0] != ENTRY:
        raise ValueError("output must contain exactly the one entry line")
    validate_entry(lines[0])

    print(f"wrote {target} ({len(ENTRY)} chars, max {MAX_CHARS})")


if __name__ == "__main__":
    main()
