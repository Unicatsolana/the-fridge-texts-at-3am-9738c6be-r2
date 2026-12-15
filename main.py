#!/usr/bin/env python3
"""Write the one-line fridge text entry to entry.txt."""

import sys
from pathlib import Path

ENTRY = (
    "sunday-you stocked me with kale, salmon, and a plan. "
    "3am wednesday: shredded cheese by the handful over the sink. "
    "i keep the receipts"
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 160:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 160")

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
