"""Eight Arms, One Ramen Pot.

A focused octopus chef in a white hachimaki headband runs a busy,
warmly lit ramen kitchen single-handedly -- or rather, eight-handedly.
Every arm has a job: stirring the great steaming pot, tossing noodles
high with chopsticks, ladling golden broth, slicing green onions,
carrying a tray of finished bowls, ringing the service bell, holding
a towel, and giving a cheerful thumbs-up. A cat, a tiny fish in its
bowl, a child, and an old man enjoy their ramen at the counter.

This program copies the finished illustration (entry-art.png, next to
this file) to /output/entry.png, the single square image the bounty
asks for.
"""

# The eight jobs, arm by arm:
#   1. stirring the huge steaming pot      5. carrying a tray of bowls
#   2. tossing noodles high                6. ringing the service bell
#   3. ladling golden broth                7. towel ready for sweat
#   4. slicing green onions                8. thumbs-up for the customers

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry-art.png"
# Default is the bounty gate path; RAMEN_OUTPUT only helps local testing.
DESTINATION = Path(os.environ.get("RAMEN_OUTPUT", "/output/entry.png"))
MAX_BYTES = 1024 * 1024  # 1 MiB gate
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from the PNG IHDR chunk (no image library needed)."""
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    return struct.unpack(">II", data[16:24])


def main() -> int:
    if not SOURCE.is_file():
        print(f"Missing illustration: {SOURCE}", file=sys.stderr)
        return 1

    data = SOURCE.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        print("entry-art.png is not a PNG file.", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry-art.png is {len(data)} bytes, over the 1 MiB limit.",
              file=sys.stderr)
        return 1
    try:
        size = png_dimensions(data)
    except ValueError as exc:
        print(f"entry-art.png looks corrupt: {exc}.", file=sys.stderr)
        return 1
    if size != EXPECTED_SIZE:
        print(f"entry-art.png is {size[0]}x{size[1]}, "
              f"expected {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}.",
              file=sys.stderr)
        return 1

    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"Served! Wrote {DESTINATION} ({len(data)} bytes). "
          "Eight arms, one ramen pot, zero waiting customers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
