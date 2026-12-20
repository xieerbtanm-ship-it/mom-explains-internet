#!/usr/bin/env python3
"""Write a one-sentence backup plan for when the Wi-Fi dies.

The program validates its single entry line and writes it, followed by
a trailing newline, to /output/entry.txt. If /output cannot be created
or written in the current environment, it falls back to a local
output/entry.txt next to this file so a local test still works.
"""

from pathlib import Path


ENTRY = (
    "When the Wi-Fi dies I call my mother, who has never once had a "
    "Wi-Fi password, and ask her to explain the internet to me, which she does."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise ValueError unless line is one line of 1-240 characters."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, without line breaks")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 240:
        raise ValueError(
            f"entry must be 1-240 characters, got {len(line)} characters"
        )


def write_entry(line: str) -> Path:
    """Write line plus a trailing newline, returning the path used."""
    validate(line)
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(line + "\n", encoding="utf-8")
        return PRIMARY_OUTPUT
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)}-character entry to {path}")


if __name__ == "__main__":
    main()
