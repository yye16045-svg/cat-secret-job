#!/usr/bin/env python3
"""make.fun entry: "One Image: The Cat's Secret Job".

Writes exactly one image, cat.png (the artwork committed in this repository),
to /output/entry.png. Pure Python standard library; no network access.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cat.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def main() -> None:
    if not os.path.isfile(SRC):
        sys.exit("missing source image: %s" % SRC)
    with open(SRC, "rb") as fh:
        data = fh.read()
    os.makedirs(OUT_DIR, exist_ok=True)
    tmp = DST + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, DST)
    print("wrote %s (%d bytes)" % (DST, len(data)))


if __name__ == "__main__":
    main()
