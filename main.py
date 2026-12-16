#!/usr/bin/env python3
"""Write a single one-liner joke to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I put my phone on Do Not Disturb to focus, then spent "
    "20 minutes supervising the silence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
