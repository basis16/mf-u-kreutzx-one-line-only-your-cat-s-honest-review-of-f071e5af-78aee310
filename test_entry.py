#!/usr/bin/env python3
"""Local gate check for the entry: mirrors the published gate.

Runs main.py, then checks /output/entry.txt is UTF-8 text of 1-120
characters, not only whitespace, a single line, and that it covers the
four details the bounty asks the cat to review: the food service, the
closed doors, the laptop, and the 3 a.m. zoomies.
"""

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 120

REQUIRED_THEMES = {
    "food service": ("room service", "food"),
    "closed doors": ("door",),
    "laptop": ("laptop",),
    "3am zoomies": ("zoomies", "3 a.m."),
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)


def main() -> None:
    run = subprocess.run(
        [sys.executable, str(REPO / "main.py")],
        capture_output=True,
        text=True,
    )
    print(run.stdout.strip())
    if run.returncode != 0:
        fail(f"main.py exited {run.returncode}: {run.stderr.strip()}")

    if not OUTPUT.exists():
        fail(f"{OUTPUT} was not created")

    raw = OUTPUT.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail(f"entry is not valid UTF-8: {exc}")

    if not (1 <= len(text) <= MAX_CHARS):
        fail(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text.strip():
        fail("entry is not a single line")

    lowered = text.lower()
    for theme, keywords in REQUIRED_THEMES.items():
        if not any(k in lowered for k in keywords):
            fail(f"entry does not cover the required theme: {theme}")

    print(f"PASS: {len(text)} chars, single line, all 4 themes covered")
    print(f"entry: {text!r}")


if __name__ == "__main__":
    main()
