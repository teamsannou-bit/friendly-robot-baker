#!/usr/bin/env python3
"""Friendly robot baker entry (make.fun u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef).

The image beside this file, entry.png, is a 1024x1024 Pixar-style picture
of a small earnest kitchen robot, dusted in flour, proudly holding a
hilariously lopsided sourdough loaf. This program copies it to the output
location, unchanged, so both grader runs produce exactly the same bytes.
Standard library only; no network.
"""
import os
import shutil
import struct
import sys


def png_dimensions(path: str) -> tuple[int, int]:
    """Read width and height from a PNG file's IHDR chunk (stdlib only).

    Raises ValueError if the file is not a PNG or its IHDR is truncated.
    """
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        width, height = png_dimensions(src)
    except (OSError, ValueError) as exc:
        print(f"entry.png is not a readable PNG: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (1024, 1024):
        print(
            f"entry.png is {width}x{height}, expected 1024x1024",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate's limits for this competition: at most 1 MiB, at most 1024x1024.
    size = os.path.getsize(dst)
    if size > 1_048_576:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
