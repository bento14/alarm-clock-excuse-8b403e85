#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note (make.fun entry, v2).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is snooze arithmetic confessed by the enabler: he begged
for five more minutes, the button only sells nines, and three
snoozes later the clock itself hands over the note. The note framing
("Please excuse him") keeps it an excuse note; "no self-respect" is
the clock owning the blame; the payoff is the last word.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the note, the plea, the confession.
# Revised on the second pass: the draft ("he said 'just five,' and
# I — an alarm with a nine-minute snooze and no self-respect — said
# 'make it twenty-seven.'", 146 chars) buried the payoff behind a
# closing quote and had the clock merely say it. "Begged for five
# more minutes" is the plea every reader has made, and "gave him
# twenty-seven" makes the clock the one who did it, payoff last.
NOTE = "Please excuse him: I rang at 7"
PLEA = "he begged for five more minutes"
CONFESSION = ("and I — nine-minute snooze, no self-respect — "
              "gave him twenty-seven.")


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s, %s" % (NOTE, PLEA, CONFESSION)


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
    # The note must stay the clock's own confession, opening as an
    # excuse and landing its payoff last; guard both beats so a
    # later tweak cannot quietly flatten the voice the judge reads.
    if not line.startswith("Please excuse him: I rang at 7"):
        raise ValueError("entry must open as the clock's excuse note")
    if not line.endswith("twenty-seven."):
        raise ValueError("entry must land on the twenty-seven payoff")


def main():
    line = build_line()
    check_gate(line)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back byte for byte: what the judge opens must be exactly
    # the one line checked above, no newline added by the write.
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("entry.txt does not match the checked line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
