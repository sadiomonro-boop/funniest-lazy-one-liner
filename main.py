#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes exactly one joke — a single line about being lazy — to
/output/entry.txt. The line is a fixed string: no randomness, no clock,
no network, no input files, so two runs produce byte-identical output.
The program also reads the file back after writing and refuses to report
success unless the bytes on disk are exactly the gated line.

The gate from the competition rules is enforced here in code, not by eye:
the entry must be 1-200 characters of UTF-8 text, not only whitespace,
and a single line (no newline characters inside the joke itself).
"""

import os

# The line. Setup + punchline in one sentence: a standing desk bought for
# productivity, defeated by sitting down to admire it from below.
LINE = "I bought a standing desk, then sat down to admire how tall it looks from below."

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check_gate(line):
    """Enforce the competition gate. Returns the character count."""
    chars = len(line)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be %d-%d"
            % (chars, MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: entry must be a single line")
    return chars


def main():
    chars = check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" and no trailing newline: the file holds exactly the line,
    # so the byte count is the character count (all ASCII here).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-check: the file on disk must be exactly the gated line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("verification failed: file on disk differs from the line")
    print("wrote %d characters to %s" % (chars, OUTPUT_PATH))


if __name__ == "__main__":
    main()
