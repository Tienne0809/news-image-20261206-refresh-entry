#!/usr/bin/env python3
"""Entry program for the make.fun competition news-image-20261206.

Writes the held front-page image to /output/entry.png.
Standard library only, no network, deterministic: the same input file
always produces a byte-identical output file.
"""
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
