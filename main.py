#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""
import os
from pathlib import Path

ENTRY = "Would not recommend: adulthood costs a fortune, runs on four hours of sleep, and the free trial was childhood."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir)
    else:
        out_path = Path(__file__).resolve().parent / "out"
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
