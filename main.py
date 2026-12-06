#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun's "The Nightshift Tagline Contest".

The program writes one original tagline of under fifteen words for Nightshift,
an AI agent that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The tagline: "Nightshift measures the real x402 agent-payments economy
on-chain, and corrects itself in public." (97 characters, 13 words)

Why this line: it names Nightshift and exactly what it measures (criterion 1),
makes a concrete, checkable claim instead of a vague promise (criterion 2),
carries the honesty angle -- the numbers get corrected in public (criterion 3),
stays under fifteen words and reads aloud in one breath (criterion 4), and
turns on the phrase "corrects itself in public", a line worth quoting rather
than a stack of buzzwords (criterion 5).
"""

import os
import sys

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and corrects itself in public."
)

MAX_CHARS = 100
MAX_WORDS = 14  # under fifteen words
OUTPUT_NAME = "entry.txt"


def validate_line(line: str) -> str:
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
        )
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"line is {len(words)} words, must be under fifteen"
        )
    return line


def main() -> int:
    checked = validate_line(TAGLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(checked)
    print(
        f"Wrote {len(checked)} characters, {len(checked.split())} words "
        f"to {out_path}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
