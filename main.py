#!/usr/bin/env python3
"""Copy the dinner-table argument line to the grader's output directory.

Reads entry.txt next to this file, validates the bounty gate
(UTF-8, at most 180 characters, a single non-blank line), and writes it
byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 180


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is blank", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry.txt must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"entry.txt is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
