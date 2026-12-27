"""Cat-sofa entry: emit the bundled picture as entry.png.

The artwork lives next to this file as picture.jpg (1024x1024 JPEG).
The grader expects the bytes at entry.png inside its output folder,
so this program verifies the picture, then copies it across.
"""

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PICTURE = ROOT / "picture.jpg"
LIMIT = 1024 * 1024


def verify(path):
    if not path.exists():
        raise SystemExit("picture.jpg is missing from the entry")
    size = path.stat().st_size
    if size == 0 or size > LIMIT:
        raise SystemExit(f"picture.jpg size out of range: {size}")
    with path.open("rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("picture.jpg does not start with JPEG magic")
    return size


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(folder) if folder else Path("/output")) / "entry.png"


def main():
    expected = verify(PICTURE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, target)
    if target.stat().st_size != expected:
        raise SystemExit("entry.png copy came out the wrong size")
    print(f"entry.png ready ({expected} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
