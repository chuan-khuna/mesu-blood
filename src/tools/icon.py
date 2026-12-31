# /// script
# requires-python = ">=3.12"
# ///
"""Makes `src/assets/imgdl.ico` from the drawing in `src/ui/icon.blood`.

    uv run src/tools/icon.py

Run it after a change of the drawing. `blood build` puts the file into the program.
"""

import re
import struct
import sys
from pathlib import Path

SOURCE = Path(__file__).parents[1]
DRAWING = SOURCE / "ui" / "icon.blood"
ICON = SOURCE / "assets" / "imgdl.ico"
SIDES = [16, 20, 24, 32, 40, 48, 64, 256]


def read_drawing() -> list[list[bytes]]:
    """The pixels of the drawing, row by row, each as blue, green, red and alpha."""
    source = DRAWING.read_text(encoding="utf-8")
    colors = {
        name: bytes.fromhex(rgb)[::-1] + b"\xff" for name, rgb in re.findall(r'\("(\w)", 0x([0-9a-f]{6})\)', source)
    }
    rows = re.findall(r'^    "([\w.]{16})",$', source, re.MULTILINE)
    if len(rows) != 16:
        sys.exit(f"{DRAWING} has {len(rows)} rows of 16 pixels, not 16.")
    return [[colors[c] if c != "." else bytes(4) for c in row] for row in rows]


def image(drawing: list[list[bytes]], side: int) -> bytes:
    """One size of the icon: a bitmap header, the pixels from the bottom up, and an empty mask."""
    near = [(2 * i + 1) * 16 // (2 * side) for i in range(side)]
    pixels = b"".join(drawing[y][x] for y in reversed(near) for x in near)
    mask = bytes((side + 31) // 32 * 4 * side)
    # The height counts the pixels and the mask.
    header = struct.pack("<IiiHHIIiiII", 40, side, side * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    return header + pixels + mask


def main() -> None:
    drawing = read_drawing()
    images = [image(drawing, side) for side in SIDES]
    table = struct.pack("<HHH", 0, 1, len(images))
    offset = len(table) + 16 * len(images)
    for side, data in zip(SIDES, images):
        # A side of 256 is written as 0.
        table += struct.pack("<BBBBHHII", side % 256, side % 256, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    ICON.write_bytes(table + b"".join(images))
    print(f"ok: wrote {ICON}")


if __name__ == "__main__":
    main()
