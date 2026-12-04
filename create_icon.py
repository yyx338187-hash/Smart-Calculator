import struct
from pathlib import Path

png = Path("icon.png").read_bytes()
if not png.startswith(b"\x89PNG\r\n\x1a\n") or len(png) < 24:
    raise ValueError("icon.png is not a valid PNG file")

width, height = struct.unpack(">II", png[16:24])
if not 1 <= width <= 256 or not 1 <= height <= 256:
    raise ValueError("PNG dimensions must be between 1 and 256 pixels")

# ICO files can contain PNG data directly; this creates one icon at the
# source image's size without requiring Pillow.
directory = struct.pack(
    "<HHH", 0, 1, 1
) + struct.pack(
    "<BBBBHHII",
    width % 256,
    height % 256,
    0,
    0,
    1,
    32,
    len(png),
    22,
)
Path("icon.ico").write_bytes(directory + png)

print("Icon created successfully!")