#!/usr/bin/env python3
"""Write the one word an agent says when it is lost to entry.txt.

Exactly one word, at most 99 characters: buffering — the sound of an
agent with no idea what to do. Deterministic: the same output on every
run. Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "buffering"
MAX_CHARS = 99


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if len(ENTRY.split()) != 1:
        raise ValueError("entry must be exactly one word")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
