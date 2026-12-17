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
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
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
