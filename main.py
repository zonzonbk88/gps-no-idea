#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — entry program.

Writes the GPS's own one-line instruction to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only.
No trailing newline; exactly one line, 1-200 characters.
"""

import os

ENTRY = "Turn right in 200 feet, drive straight for eleven miles, then wave at the intersection we have passed four times."

assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert "\n" not in ENTRY, "entry must be exactly one line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
