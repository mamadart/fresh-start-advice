#!/usr/bin/env python3
"""Emit the fresh-start advice line to /output/entry.txt.

Reads entry.txt next to this file, strips surrounding whitespace, and
writes the exact line to /output/entry.txt so the harness can judge it.
"""

from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"
TARGET = Path("/output/entry.txt")


def load_line() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        raise SystemExit("entry.txt is empty")
    return line


def main() -> None:
    line = load_line()
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {TARGET}")


if __name__ == "__main__":
    main()
