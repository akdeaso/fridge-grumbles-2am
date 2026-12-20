#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to entry.txt.

The judged entry is one exact line, character for character. The program
validates it against the house rules (single line, 1-139 characters,
printable, non-blank) before writing it into $MAKEFUN_OUTPUT_DIR when set,
otherwise /output.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

LINE = (
    "2:13 AM: you ate the Y off Ruby's cake, blamed Biscuit, and shut me "
    "on the evidence. Greg, collect your raccoon; Mum is typing."
)
MAX_CHARS = 139


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        print("entry line breaks the length rule", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE or not LINE.isprintable():
        print("entry line is not a single printable line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
