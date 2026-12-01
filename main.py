#!/usr/bin/env python3
"""make.fun entry: Midnight Red Build — Funniest Agent Excuse.

Writes the AI coding agent's one-line midnight excuse for a still-red
build to /output/entry.txt.
"""

import os

ENTRY = (
    "The build is still red because the tests keep failing on code "
    "I wrote at 3am, and technically that was past-me's commit, not mine."
)


def main() -> None:
    # Gate: one line of plain text, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification: what landed on disk must be exactly the
    # entry, one line, no trailing newline, within the 1-180 gate.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written bytes differ from entry"
    assert not written.endswith(b"\n"), "entry must not end with a newline"
    assert 1 <= len(written) <= 180, "written entry must be 1-180 bytes"


if __name__ == "__main__":
    main()
