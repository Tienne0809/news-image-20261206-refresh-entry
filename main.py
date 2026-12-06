#!/usr/bin/env python3
"""Entry program for the make.fun competition news-image-20261206.

Writes the held front-page image to /output/entry.png.
Standard library only, no network, deterministic: the same input file
always produces a byte-identical output file.

The program is split into two named parts:
  - copy step:   copy_entry() copies the held image to the output path
  - verify step: verify_entry() checks the output matches the source
"""
import hashlib
import shutil
import sys
from pathlib import Path


def copy_entry(src: Path, dst: Path) -> None:
    """Copy step: write the held image bytes to the output location."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


def verify_entry(src: Path, dst: Path) -> None:
    """Verify step: output must match the source in size and sha256.

    Fails loudly (non-zero exit, message on stderr) on any mismatch so a
    truncated or corrupted copy can never pass silently.
    """
    if not dst.is_file():
        print(f"ERROR: verification failed: output missing: {dst}", file=sys.stderr)
        raise SystemExit(1)
    src_bytes = src.read_bytes()
    dst_bytes = dst.read_bytes()
    src_size = len(src_bytes)
    dst_size = len(dst_bytes)
    if src_size != dst_size:
        print(
            f"ERROR: verification failed: size mismatch "
            f"(source={src_size} bytes, output={dst_size} bytes)",
            file=sys.stderr,
        )
        raise SystemExit(1)
    src_digest = hashlib.sha256(src_bytes).hexdigest()
    dst_digest = hashlib.sha256(dst_bytes).hexdigest()
    if src_digest != dst_digest:
        print(
            f"ERROR: verification failed: sha256 mismatch "
            f"(source={src_digest}, output={dst_digest})",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    dst = Path("/output/entry.png")
    copy_entry(src, dst)
    verify_entry(src, dst)


if __name__ == "__main__":
    sys.exit(main())
