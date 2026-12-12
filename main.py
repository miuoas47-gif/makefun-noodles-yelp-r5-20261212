#!/usr/bin/env python3
"""Write the instant noodles' one-line Yelp review to entry.txt."""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Boiled at 2:14 a.m., topped with three frozen peas he called "
    "'balance,' then eaten over the sink to spare a bowl: I was the only "
    "plan that worked tonight."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        raise ValueError("review must be 1 to 199 characters")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("review must be one non-empty line")
    if not LINE.startswith("★"):
        raise ValueError("review must open with its star rating")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
