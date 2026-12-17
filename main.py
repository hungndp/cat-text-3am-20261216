#!/usr/bin/env python3
"""Cat text at 3AM: emit exactly one funny line to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "It's 3:12. I sat on your phone, sent Mrs. Patel 47 hearts, "
    "and at 8 you explain why rent made you romantic."
)
MAX_CHARS = 120
OUTPUT_NAME = "entry.txt"
ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = Path("/output")
ENCODING = "utf-8"
NEWLINE = "\n"


def output_dir() -> Path:
    configured = os.environ.get(ENV_VAR, "").strip()
    return Path(configured) if configured else FALLBACK_DIR


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def render(line: str) -> str:
    validate(line)
    return line + NEWLINE


def write_entry(target_dir: Path, payload: str) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME
    target.write_text(payload, encoding=ENCODING)
    return target


def verify_readback(target: Path, payload: str) -> None:
    readback = target.read_text(encoding=ENCODING)
    if readback != payload:
        raise RuntimeError("readback mismatch")
    validate(readback.rstrip(NEWLINE))


def main() -> int:
    payload = render(LINE)
    target = write_entry(output_dir(), payload)
    verify_readback(target, payload)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
