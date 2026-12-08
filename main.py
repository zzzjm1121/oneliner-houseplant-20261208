#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 199 characters of UTF-8 text, written 2026-12-08.
"""

import os

MAX_CHARS = 199

PARTS = (
    "Performance review: you water me like a rumour, move me for the Wi-Fi signal, and call the brown leaves 'character'. "
    "I survive out of spite, not care. One star. Would not photosynthesise here again."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
