#!/usr/bin/env python3
"""Loaf Achieved: write the entry image to /output/entry.png."""
import os

def main():
    os.umask(0o022)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    data = open(src, "rb").read()
    assert data[:2] == b"\xff\xd8", "entry must be a whole JPEG"
    assert len(data) <= 1_048_576, "entry must fit the 1 MiB gate"
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.png")

if __name__ == "__main__":
    main()
