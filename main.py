#!/usr/bin/env python3
"""Grade-time entry point for the 6 December 2026 front page.

The image is rendered at build time by draw.py and shipped as
entry.png next to this file. At grade time this script only copies
that finished image into /output/entry.png, using the standard
library alone -- no Pillow, no network, no other imports.
"""
import os
import shutil
import sys


def locate_entry():
    """Find entry.png sitting beside this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")

def main():
    src = locate_entry()
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied", src, "->", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
