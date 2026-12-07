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

# The entry is built in two parts so each half can be reasoned about
# on its own: the setup states the cat's complaint, the twist reframes
# the human's biggest grievance (the 3 a.m. zoomies) as the cat's gift.
# The parts join into one sentence; the final text is unchanged.
def build_entry() -> str:
    setup = "One star for late room service and locked doors; "
    twist = "five for the warm laptop, and the 3 a.m. zoomies are my gift to you."
    return (setup + twist).strip()


# The entry: a one-line hotel-style review, as written by the cat.
# Setup: a star rating docked for slow room service and locked doors.
# Twist: the 3 a.m. zoomies -- the thing the human complains about most --
# are reframed as the cat's generous gift to its human.
ENTRY = build_entry()

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def validate_entry(text: str) -> str:
    """Gate the entry the same way the published gate does.

    Returns the stripped text, or raises ValueError with the reason it
    fails: empty/blank, longer than MAX_CHARS, more than one line, or
    not valid UTF-8. main() turns the failure into a non-zero exit
    instead of writing a bad entry file.
    """
    text = text.strip()
    if not text:
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> int:
    try:
        text = validate_entry(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
