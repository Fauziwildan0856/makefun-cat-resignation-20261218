#!/usr/bin/env python3
"""Entry generator for The Cat's One-Line Resignation Letter bounty."""

import os
import sys
from pathlib import Path

ENTRY = "Re: 1,406 door openings, all refused. Effective immediately, I resign. The log has been filed with the dog, now upstairs unsupervised."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("verification failed: read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= 200):
        print(f"verification failed: length {len(written)} outside 1-200", file=sys.stderr)
        return 1
    if len(written.split()) > 25:
        print(f"verification failed: {len(written.split())} words exceeds 25", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("verification failed: entry is not one line", file=sys.stderr)
        return 1
    if written != written.strip():
        print("verification failed: leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\t" in written or "  " in written:
        print("verification failed: tab or double-space in entry", file=sys.stderr)
        return 1

    print(f"ok: {len(written)} chars, {len(written.split())} words -> {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
