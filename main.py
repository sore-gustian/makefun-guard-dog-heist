"""Bribed With Cheese.

A wordless frame: the guard dog, in its vest and badge, has taken a
single cheese cube as payment and is escorting the raccoon it was meant
to stop straight to the open bacon drawer, paw raised like a tour guide.
No captions anywhere; the bribe in his mouth, the proud grin and the
wagging tail confess for him, and they do, immediately.
"""

import os
import shutil
import struct

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def check_png(path: str) -> None:
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png must be a PNG"
    width, height = struct.unpack(">II", header[16:24])
    assert 1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE, (width, height)
    assert os.path.getsize(path) <= MAX_BYTES, "the gate caps the image at 1 MiB"


def main() -> None:
    check_png(SOURCE)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()
