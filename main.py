#!/usr/bin/env python3
"""The Fridge Texts at 3AM: write the one line a fridge would text."""

import os
from pathlib import Path

ENTRY = (
    "3am. You opened me, stared, closed me, came back. "
    "The leftover noodles are dressed up and you're still not committing."
)
LIMIT = 160


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line within the limit")
    if "  " in ENTRY or not ENTRY[0].isalnum():
        raise ValueError("entry must read as one clean text message")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
