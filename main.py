#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Name the Group Chat Between You and the Judge AI".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

TEXT = "Me: Begging for a 10/10. The Judge: Typing 'Interesting…' Since Tuesday\n"
MAX_CHARS = 140


def main() -> None:
    body = TEXT.rstrip("\n")
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry exceeds the gate limit")
    if "\n" in body:
        raise ValueError("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(TEXT.encode("utf-8"))
    if target.read_bytes() != TEXT.encode("utf-8"):
        raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
