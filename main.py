#!/usr/bin/env python3
"""Validator for the just-one-more-dependency excuse.

The joke is transitive bloat with a date-parsing punchline: 214
friends arrived and none of them can do the one job. Keep it one
line, under the 200-character gate, punchline last."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 200
REQUIRED = ("one more dependency", "214 friends", "none of them can parse a date")


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in line:
            problems.append(f"required beat missing: {phrase}")
    if "http" in line.lower():
        problems.append("no links in the excuse")
    problems.extend(polish(line))
    return problems


def polish(line: str) -> list[str]:
    """Second pass: ask first, bloat second, date punchline last."""
    notes = []
    if not line.startswith("I only need one more dependency:"):
        notes.append("the ask opens the excuse")
    if not line.endswith("parse a date."):
        notes.append("close on the date nobody can parse")
    if line.count("dependency") != 1:
        notes.append("one dependency asked for, exactly")
    if "  " in line:
        notes.append("single spaces throughout")
    if not 16 <= len(line.split()) <= 24:
        notes.append("one tight spoken line")
    return notes


def main() -> int:
    line = ENTRY.read_text(encoding="utf-8")
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, 214 friends, zero date parsers -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
