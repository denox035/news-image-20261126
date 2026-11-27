#!/usr/bin/env python3
"""news-image-20261126 entry program.

Writes the poster image (entry.png, bundled beside this file) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). Standard library only,
no network, fully deterministic: both runs write the same bytes.

The poster sums up Thursday 26 November 2026: mines in the Strait of
Hormuz, the US tariff salvo, Asia's rebound, missiles over Kyiv, and the
postponed Macy's parade. Every figure on it was checked against live
news sources (Reuters, AP, USTR, UKMTO) before the image was drawn.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
