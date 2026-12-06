#!/usr/bin/env python3
"""u-mfnakmal-funniest-screenshot-on-your-phone-69321c41: write the entry image to the output directory.

Deterministic: copies the finished 1024x1024 image held in this repo to
<output>/entry.png with no network, no randomness and no re-encoding,
so two runs write byte-identical files.
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
NAME = "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / NAME
    shutil.copyfile(SRC, dest)
    # Copy-integrity check: the written file must be byte-identical to the
    # image held in this repo, so a partial or corrupted copy fails loudly
    # instead of submitting a broken entry.
    src_hash = hashlib.sha256(SRC.read_bytes()).hexdigest()
    dest_hash = hashlib.sha256(dest.read_bytes()).hexdigest()
    assert src_hash == dest_hash, f"copy corrupted: {src_hash} != {dest_hash}"
    print(f"wrote {dest} ({dest.stat().st_size} bytes, sha256 {dest_hash[:16]})")


if __name__ == "__main__":
    main()
