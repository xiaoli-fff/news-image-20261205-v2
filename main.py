#!/usr/bin/env python3
"""Copy entry.png to the make.fun output directory.

Deterministic: no network, no clock reads, no randomness. The image is
rendered separately by draw_frontpage.py; this script only copies it.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve_paths():
    """Return (source_image, destination_dir) for this run."""
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return src, out_dir


def copy_entry(src, out_dir):
    """Copy the rendered front page into the output directory."""
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


def main():
    src, out_dir = resolve_paths()
    copy_entry(src, out_dir)


if __name__ == "__main__":
    main()
