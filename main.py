#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line — the honest review a cat would give its human —
to /output/entry.txt. The line is at most 120 characters, as the gate
requires.
"""

import os

ENTRY = (
    "Food: tardy. Doors: shut. Laptop: stolen back. "
    "But my 3am zoomies trained him to wake on time \u2014 verdict: trainable."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> str:
    """Write the review to /output/entry.txt and return it."""
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    line = write_entry()
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")
