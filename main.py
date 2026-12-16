#!/usr/bin/env python3
"""Write the funniest one-line text a cat would send at 3 A.M.

The joke is built on one small household incident, performed as the
cat's own text rather than narrated about it. The cat opens with the
owner-manager's order ("Wake up"), does one concrete physical act a
cat actually does at night -- pawing a phone unlocked and butt-dialing
-- with a precise count (14 times) aimed at a second party, the
owner's boss. The twist lands last and stops there: the cost falls on
the owner, still running at 7 in the morning, when he must explain to
his boss why the cat deserves a raise -- the cat stays the superior,
the owner merely its staff. No coda after the punchline, and no
stage-direction header labels the hour; the sabotage itself is
unmistakably a 3 A.M. cat act.
"""

import os
import sys
from pathlib import Path

# One line, 113 characters: under the 120-character gate with headroom.
ENTRY = (
    "Wake up. I pawed your phone unlocked, butt-dialed your boss "
    "14 times, and at 7 you explain why I deserve a raise."
)

MAX_CHARS = 120


def output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set, else the /output fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def check_gate(text: str) -> None:
    """Fail loudly if the entry would break the one-line gate."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")


def main() -> int:
    check_gate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back what actually landed on disk and verify it byte for byte.
    written = target.read_bytes()
    expected = (ENTRY + "\n").encode("utf-8")
    if written != expected:
        raise RuntimeError(f"readback mismatch: {written!r} != {expected!r}")
    lines = written.decode("utf-8").splitlines()
    if len(lines) != 1 or lines[0] != ENTRY:
        raise RuntimeError("readback is not the single entry line")
    print(f"wrote {target} ({len(ENTRY)} chars, one line)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
