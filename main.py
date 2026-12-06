#!/usr/bin/env python3
"""World news 6 December 2026 — one-image front page.

Grade-time program for the make.fun bounty news-image-20261206.
It needs nothing but the standard library: it copies the front page
this repository already holds (entry.png, rendered at build time)
to /output/entry.png. No network, no Pillow, no drawing at grade time.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print("wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
