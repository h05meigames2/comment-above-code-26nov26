#!/usr/bin/env python3
"""Writes the entry for make.fun bounty u-mfnakmal-the-comment-above-the-code-35e38026.

One funny, painfully honest line, as if it were the comment a developer left
above fragile production code. The program writes it to /output/entry.txt
and validates the bounty gate at runtime: exactly one line, at most
200 characters.
"""

import os

ENTRY = "// The tests pass because the tests are wrong too. Together, they cancel out — do not fix either one."

def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, over the 200-char limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back what was written and prove the gate holds on disk, not
    # just in memory: exactly one line, identical to ENTRY, within limit.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written entry does not match ENTRY"
    assert written.count("\n") == 1, "entry file must contain exactly one line"
    assert len(written.rstrip("\n")) <= 200, "entry file exceeds 200 chars"

if __name__ == "__main__":
    main()
