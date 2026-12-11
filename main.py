#!/usr/bin/env python3
"""Write the fridge-at-3-a.m. entry image to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    if len(data) > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB limit")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
