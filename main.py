#!/usr/bin/env python3
"""Moon-review entry writer, rebuilt by Mira in the parent session.

The competition wants a single line, 1 to 140 characters, in the
Moon's voice reviewing Earth. This program emits that line to
entry.txt inside $MAKEFUN_OUTPUT_DIR (falling back to /output),
with no trailing newline, then proves the bytes on disk match the
pinned digest before reporting success. Standard library only;
nothing here touches the network or the clock, so every run is
identical.
"""

import hashlib
import os
import sys

REVIEW = (
    "By your third landing, you were playing golf. So "
    "that's what the flags were for."
)
EXPECTED_SHA256 = (
    "8434d4e18c694e7175a4aa7d0909048749127e0a2afcf7d800dd30482d34a5ec"
)


def emit() -> int:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    payload = REVIEW.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        print("entry.txt differs from the intended line", file=sys.stderr)
        return 1
    digest = hashlib.sha256(on_disk).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"digest {digest} does not match the pin", file=sys.stderr)
        return 1
    print(f"entry.txt: {len(on_disk)} bytes, sha256 {digest}, verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
