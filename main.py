#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry (program/v1).

Writes a single original line promoting Indonesia to /output/entry.txt.

The competition gate (sealed scorer) requires the file to be UTF-8 text
of 1-280 characters, not only whitespace. Because the entry is judged as
one line, this program additionally refuses any line break inside the
text, and writes the file with no trailing newline so the bytes on disk
are exactly the judged line.
"""

import os
import sys

ENTRY = (
    "Watch sunrise spill over a smoking volcano, eat rendang with your "
    "hands at a roadside warung, then fall asleep to waves on a black-sand "
    "beach \u2014 one afternoon in Indonesia, and home will never taste the same."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 280


def gate_ok(text):
    """Check the competition gate plus the one-line rule.

    Gate: 1-280 characters, not only whitespace, valid UTF-8.
    One-line rule: no line break anywhere in the text, so the file
    holds exactly one line.
    """
    if not isinstance(text, str):
        return False
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not gate_ok(ENTRY):
        print("gate failed: entry is %d chars" % len(ENTRY), file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
