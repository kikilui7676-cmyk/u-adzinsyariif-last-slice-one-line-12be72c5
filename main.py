#!/usr/bin/env python3
"""Entry for make.fun bounty u-adzinsyariif-last-slice-one-line-12be72c5.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Eight of us came in this box. Now it's just me. "
    "The box is my apartment now, and the rent is my dignity."
)


def main() -> None:
    # The bounty caps the entry at 140 characters; fail loudly, never submit long.
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, over the 140 cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry to {out_path}")


if __name__ == "__main__":
    main()
