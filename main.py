#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM

An empty mug at 3 PM, telling the other mugs about the water cooler.
"""
import os

TEXT = "3 PM. Still empty. I've started telling the other mugs you're in a committed relationship with the water cooler."
assert len(TEXT) + 1 <= 160


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
