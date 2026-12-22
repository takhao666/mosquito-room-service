#!/usr/bin/env python3
"""Mosquito Room Service — one-line entry for make.fun."""
import os
from pathlib import Path

LINE = "3:17 a.m. behind your water glass — I bit the elbow left outside the blanket like room service."
MAX_CHARS = 100


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE and LINE == LINE.strip() and LINE, "one clean line only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
