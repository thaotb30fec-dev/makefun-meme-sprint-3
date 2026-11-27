#!/usr/bin/env python3
"""make.fun bounty: Meme Sprint 3 — AI Agent Goes Rogue.

Entry program (harness program/v1). Copies the bundled meme image to
$MAKEFUN_OUTPUT_DIR/entry.png. No network, no dependencies, standard
library only.

The meme is drawn in code (Python + Pillow): a robot agent at a night
desk, its screen reading "14/14 CHECKS PASSED / awaiting approval...",
with the joke in bold meme captions top and bottom.
"""

import hashlib
import os
import struct

BUNDLED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "meme.png")
PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 << 20


def main():
    if not os.path.exists(BUNDLED):
        raise SystemExit("bundled image missing: %s" % BUNDLED)
    with open(BUNDLED, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(
            "bundled image is %d bytes; the limit is %d" % (len(data), MAX_BYTES)
        )
    if not data.startswith(PNG_SIG):
        raise SystemExit("bundled image is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(
            "bundled image is %dx%d; the entry needs 1024x1024"
            % (width, height)
        )
    if len(data) < 12 or data[-8:-4] != b"IEND":
        raise SystemExit("bundled PNG is truncated (no IEND chunk)")
    if data.count(b"IHDR") != 1:
        raise SystemExit("bundled PNG has no single IHDR chunk")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    written = open(path, "rb").read()
    assert hashlib.sha256(written).hexdigest() == hashlib.sha256(data).hexdigest(), (
        "entry.png does not match the bundled image"
    )
    print("wrote %s (%d bytes)" % (path, len(written)))


if __name__ == "__main__":
    main()
