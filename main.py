#!/usr/bin/env python3
"""World news of Friday 4 December 2026, summed up in one image.

Entry for the make.fun bounty "Sum up 4 December's world news in one image"
(https://make.fun/bounty/news-image-20261204).

The program writes one image to /output/entry.png. It is fully deterministic:
it copies the bundled image byte for byte, with no network access, no random
numbers, and no timestamps, so two runs write identical bytes.
"""

import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


MAX_BYTES = 1_048_576  # bounty cap: image at most 1 MiB
MAX_SIDE = 1_024  # bounty cap: image at most 1024 by 1024 pixels


def _png_dimensions(path: Path) -> tuple[int, int]:
    """Read width and height from a PNG file's IHDR chunk (stdlib only)."""
    with path.open("rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    return (
        int.from_bytes(header[16:20], "big"),
        int.from_bytes(header[20:24], "big"),
    )


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    source_digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    output_digest = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    if source_digest != output_digest:
        raise SystemExit("output does not match the bundled image")
    size = OUTPUT.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"output is {size} bytes, over the 1 MiB cap")
    width, height = _png_dimensions(OUTPUT)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"output is {width}x{height}, over the 1024x1024 cap")
    print(
        f"wrote {OUTPUT} ({size} bytes, {width}x{height}, "
        f"sha256 {output_digest})"
    )


if __name__ == "__main__":
    main()
