#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is mercy with a smirk: the clock rang, saw its owner
dreaming he was already at work, and refused to make the poor man
clock in twice. The note framing ("Please excuse him") keeps it an
excuse note; "even I" is the smug clock owning the decision to let
him sleep; the payoff lands on the last three words.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the note, the dream, the mercy.
# Revised on the second pass: "I didn't want to make him" was soft
# and blameless; "even I wouldn't make a man" is shorter, smugger,
# and puts the clock's own voice in charge of the lateness.
NOTE = "Please excuse him: I rang at 7"
DREAM = "but he was dreaming he was already at work"
MERCY = "and even I wouldn't make a man clock in twice."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s, %s" % (NOTE, DREAM, MERCY)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate: UTF-8, 1..200 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line is %d chars, gate is 1..%d"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")  # raises if not encodable
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main():
    line = build_line()
    check_gate(line)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
