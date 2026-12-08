#!/usr/bin/env python3
"""The Office One-Liner Open — one joke about office life.

Writes a single office joke to /output/entry.txt (gate: 1-280 chars).
The joke is in a real coworker's voice: the boss's "we're a family"
line, turned back on itself.
"""

import os

LINE = (
    "The boss calls it 'family' \u2014 which explains why we're all "
    "pretending to like each other and nobody gets paid enough to leave."
)


def main() -> None:
    # Gate: entry must be 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
