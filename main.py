#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line -- the honest review a cat would give its human --
to /output/entry.txt. The line is 1-120 UTF-8 characters, one sentence,
covering the food service, the closed doors, the warm laptop, and the
3 a.m. zoomies policy.

No network, no external dependencies, no secrets: the text is fixed in
this file and written verbatim.
"""

import os
import sys

# The entry: a one-line hotel-style review, as written by the cat.
# Setup: a star rating docked for slow room service and locked doors.
# Twist: the 3 a.m. zoomies -- the thing the human complains about most --
# are reframed as the cat's generous gift to its human.
ENTRY = (
    "One star for late room service and locked doors; "
    "five for the warm laptop, and the 3 a.m. zoomies are my gift to you."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # must be valid UTF-8 text

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
