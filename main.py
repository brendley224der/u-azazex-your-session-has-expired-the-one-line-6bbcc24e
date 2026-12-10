#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the "your session has expired, please log in again" notice, rewritten
to be as funny and as painful as possible.

Pure Python standard library only; deterministic output.
"""

import os

# The line: the setup is the familiar notice; the punch lands on the
# final words. The sting is not just that the work is gone -- it left
# you for someone who remembers their password.
LINE = (
    "Your session has expired. Please log in again. "
    "Your unsaved work has already left \u2014 "
    "with someone who actually remembers their password."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
