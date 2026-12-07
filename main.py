#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original AI one-line joke to /output/entry.txt.
Python standard library only, no network, no randomness, no clock:
the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "I told the AI to be more human, so now it confidently gives "
    "wrong answers and calls it experience."
)


def main() -> int:
    # Gate: one line, 1-280 characters, not whitespace-only.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip() or "\n" in JOKE:
        print("joke must be one line of 1-280 characters", file=sys.stderr)
        return 1
    # Read-back validation (added on re-check): the joke is exactly the
    # verified 98 characters, one line, before anything is written.
    if len(JOKE) != 98:
        print(f"joke is {len(JOKE)} chars, expected the verified 98",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(JOKE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != JOKE:
        print("output differs from joke", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
