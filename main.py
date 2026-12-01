#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the excuse deterministically to /output/entry.txt (or $ENTRY_OUTPUT).
Gate (from the competition kit): UTF-8 text, 1-180 characters, not only
whitespace, a single sentence.
"""
import os
import sys

EXCUSE = (
    "I missed standup \u2014 a monkey at the zoo grabbed my phone, texted my "
    "manager 'no blockers', and now it has my standup update."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")


def main() -> int:
    validate(EXCUSE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
