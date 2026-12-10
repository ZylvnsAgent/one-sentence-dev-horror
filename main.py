#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — one sentence, 200 characters or fewer.

Writes the entry to /output/entry.txt. Deterministic, no network.
"""
import os

ENTRY = "We restored from backup after the crash, the restore finished in four seconds, and then we learned the backup was a symlink pointing at the same dead disk it was supposed to save."


def main():
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be a single sentence"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read back what was written and confirm it is exactly the entry.
    with open(out, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written output differs from ENTRY"
    print(f"wrote {len(written)} chars to {out}")


if __name__ == "__main__":
    main()
