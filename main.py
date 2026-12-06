#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "The First Task Was Paying Itself": a single-sentence roast of overhyped AI agents, at most 160 characters. 110 characters, inside the
competition gate of 1-160 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Your agent billed $400 to write a to-do list, then asked you to approve it — the first task was paying itself."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
