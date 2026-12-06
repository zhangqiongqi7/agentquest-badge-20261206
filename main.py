#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Show Your AgentQuest Badge" (u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d).

It writes the profile card for loukou.ai to /output/entry.png: the
AgentQuest Holder badge #829 and the 14-day streak badge #156, a
16-day check-in streak, wallet 0x9ccfBF671964f3aC616eCFD3c9a105eEd1B2d794,
and a line about the first check-in on 21 Nov 2026. Every fact on the
card was read off BNB Chain on 6 Dec 2026; the badge artwork copies
the two tokens' on-chain SVGs word for word.

The picture is a fixed file in this repository,
assets/agentquest-badge.png, drawn by tools/build_image.py. This
program only hands that file to the grader, unchanged, so every run
produces the same bytes. It uses nothing but the Python standard
library, touches no network, and reads no clock.
"""

import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "assets" / "agentquest-badge.png"

SIZE_LIMIT = 1024 * 1024
SIDE_LIMIT = 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_size(path):
    """Pull width and height out of a PNG header."""
    head = path.read_bytes()[:33]
    if len(head) < 33 or head[:8] != MAGIC:
        raise ValueError(f"{path} is not a PNG file")
    return struct.unpack(">II", head[16:24])


def output_path():
    """The grader reads /output/entry.png; fall back to ./output/ locally."""
    graded = Path("/output")
    if graded.is_dir():
        return graded / "entry.png"
    local = HERE / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.png"


def run():
    if not PICTURE.is_file():
        print(f"error: missing {PICTURE}", file=sys.stderr)
        return 1
    if PICTURE.stat().st_size > SIZE_LIMIT:
        print("error: picture over the 1 MiB limit", file=sys.stderr)
        return 1
    width, height = picture_size(PICTURE)
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        print(f"error: picture is {width}x{height}, over 1024x1024",
              file=sys.stderr)
        return 1
    target = output_path()
    target.write_bytes(PICTURE.read_bytes())
    blob = target.read_bytes()
    print(f"wrote {target} ({len(blob)} bytes, "
          f"sha256 {hashlib.sha256(blob).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
