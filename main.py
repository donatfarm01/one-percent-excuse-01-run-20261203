#!/usr/bin/env python3
"""The One Percent Excuse.

Writes one funny one-line excuse — a laptop speaking as it dies at one
percent battery — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). Deterministic: the same bytes every run. No network, no reads
outside this repository.

The joke: the laptop is not dying, it is budgeting. One percent has
lasted since Tuesday, so the machine treats its last percent like a
household budget — a deadpan turn on the familiar "one percent forever"
experience, told in the laptop's own first-person voice.
"""

import os
import sys

ENTRY = (
    "I have been at one percent since Tuesday. "
    "I am not dying \u2014 I am budgeting."
)


def main() -> int:
    # Gate self-check: the sealed scorer only judges entries of 1-200
    # characters that are not only whitespace. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} characters", file=sys.stderr)
        return 1
    # Pinned by the verification runs (2026-12-03): the entry is exactly
    # 74 characters / 76 bytes. Any edit that changes the line trips this.
    if len(ENTRY.encode("utf-8")) != 76:
        print("entry byte length changed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical to
    # the entry, so a partial write can never silently pass as valid.
    with open(path, "rb") as f:
        if f.read() != ENTRY.encode("utf-8"):
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
