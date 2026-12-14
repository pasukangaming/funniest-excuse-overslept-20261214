#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Excuse You Overslept With.

Reads the one-line excuse from line.txt, validates it against the
competition rules (a single line, at most 120 characters), and writes
it to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 120
HERE = Path(__file__).resolve().parent


def load_line() -> str:
    raw = (HERE / "line.txt").read_text(encoding="utf-8")
    lines = [part.strip() for part in raw.splitlines() if part.strip()]
    if len(lines) != 1:
        raise ValueError(f"line.txt must hold exactly one line, found {len(lines)}")
    return lines[0]


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    lowered = line.lower()
    for beat in ("cat", "dawn", "purred", "lullaby"):
        if beat not in lowered:
            raise ValueError(f"entry lost its {beat!r} beat; the excuse needs it")
    if "'lullaby, do not disturb.'" not in lowered:
        raise ValueError("entry must end on the quoted 'lullaby, do not disturb.' tag")


def main() -> int:
    line = load_line()
    validate(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")

    written = out_path.read_text(encoding="utf-8").strip()
    if written != line:
        raise RuntimeError("read-back mismatch: entry.txt differs from line.txt")

    print(f"entry.txt written ({len(line)} chars): {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
