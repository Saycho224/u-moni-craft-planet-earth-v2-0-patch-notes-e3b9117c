#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Reads the authored one-line patch note from entry.txt (shipped in this
repository) and writes it, byte for byte, to the output directory as
entry.txt. Python 3.13 standard library only; no network, no secrets.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")

    if not text or not text.strip():
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if len(text) > 180:
        print(f"entry.txt is {len(text)} chars, over the 180-char gate",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")

    # Read back what was written and verify it matches the source exactly.
    written = target.read_text(encoding="utf-8")
    written_digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    if written != text or written_digest != digest:
        print("verification failed: written entry.txt differs from source",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
