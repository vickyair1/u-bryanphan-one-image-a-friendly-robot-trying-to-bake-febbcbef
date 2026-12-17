"""Emit the proud little robot baker picture for the make.fun bounty.

The artwork ships beside this program as ``entry.png`` (1024x1024).
Running the program copies those exact bytes into the output folder
the grader provides, so every run produces the identical picture.
"""

import os
import shutil
from pathlib import Path

PICTURE_NAME = "entry.png"


def picture_source() -> Path:
    """Locate the shipped artwork next to this file, not the cwd."""
    return Path(__file__).resolve().parent / PICTURE_NAME


def output_folder() -> Path:
    """Return the grader's output folder, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def deliver() -> Path:
    """Copy the picture into place and make it world-readable."""
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / PICTURE_NAME
    shutil.copyfile(picture_source(), destination)
    os.chmod(destination, 0o644)
    return destination


def main() -> None:
    written = deliver()
    print(f"wrote {written} ({written.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
