#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.

Stdlib only: the grader runs with no third-party packages installed, so
this file imports nothing but os, shutil and hashlib. The image itself is
rendered at build time by gen.py (Pillow) and committed as entry.png.
Revision b175 (27 Nov 2026): entry.png re-rendered with the corrected
Hamas security-chief item and an all-English DATE CHECK strip; this file
itself is unchanged in behaviour and still copies that file verbatim.
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
DST = os.path.join(DST_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png too big: {size} bytes (limit {MAX_BYTES})")
    with open(SRC, "rb") as fh:
        head = fh.read(8)
        if head != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a PNG file")
        fh.seek(0)
        digest = hashlib.sha256(fh.read()).hexdigest()
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    # Verify the copy byte-for-byte: a truncated or partial copy must fail
    # loudly here rather than shipping a corrupt image to the grader.
    with open(DST, "rb") as fh:
        check = hashlib.sha256(fh.read()).hexdigest()
    if check != digest:
        raise SystemExit("copy checksum mismatch")
    print(f"copied entry.png ({size} bytes) sha256={digest} -> {DST}")


if __name__ == "__main__":
    main()
