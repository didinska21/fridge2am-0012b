#!/usr/bin/env python3
"""The 2 a.m. fridge excuse — a single deterministic line entry.

Design note: the joke turns on evidence plus extortion. A missing snack
is a mystery; timestamped 2:04 a.m. footage makes the fridge a witness,
and "my silence isn't free" makes it a blackmailer. Thirteen words,
three beats: loss, proof, price.
"""

from pathlib import Path

ENTRY = "Your snack's gone. I have 2:04 a.m. footage, and my silence isn't free."


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    assert len(ENTRY) <= 100, f"entry too long: {len(ENTRY)} chars"
    assert len(ENTRY.split()) < 15, f"entry has too many words: {len(ENTRY.split())}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
