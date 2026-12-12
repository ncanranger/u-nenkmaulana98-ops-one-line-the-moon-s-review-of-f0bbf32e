#!/usr/bin/env python3
"""The Moon's Review of Earth: Golf by the Third Landing — entry program.

Writes the one-line entry (80 characters, inside the
1-140 character gate) to <output>/entry.txt, where
<output> is $MAKEFUN_OUTPUT_DIR or /output. Stdlib only, deterministic,
no network: the line is written byte-exact with no trailing newline,
then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LINE = (
    "By your third landing, you were playing golf. So "
    "that's what the flags were for."
)
LINE_SHA256 = "8434d4e18c694e7175a4aa7d0909048749127e0a2afcf7d800dd30482d34a5ec"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LINE_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
