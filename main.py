#!/usr/bin/env python3
"""Emit the bundled entry image to the harness output directory.

The artwork ships beside this script as entry.png; running the program
places an identical copy at <output dir>/entry.png for the gate scorer.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path.cwd() / "output"


def check_source(source: Path) -> None:
    if not source.is_file():
        raise SystemExit(f"missing bundled image: {source}")
    with source.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit(f"bundled image is not a PNG: {source}")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    check_source(source)
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    # Stage beside the target, fix permissions there, then rename in one
    # step: a reader never sees a half-copied file or the wrong mode.
    staging = destination_dir / ".entry.png.staging"
    try:
        shutil.copyfile(source, staging)
        os.chmod(staging, 0o644)
        os.replace(staging, destination)
    finally:
        staging.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
