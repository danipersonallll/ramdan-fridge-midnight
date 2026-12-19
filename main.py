#!/usr/bin/env python3
"""One Line: The Fridge at Midnight - a single-sentence entry."""
import os
from pathlib import Path

JOKE = (
    "Opening the fridge at midnight isn't hunger, it's an audit: I check "
    "whether the cheese has forgiven me for lunch, then eat standing up so "
    "the calories count as a meeting, not a meal."
)


def main() -> None:
    assert 0 < len(JOKE) <= 280, len(JOKE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
