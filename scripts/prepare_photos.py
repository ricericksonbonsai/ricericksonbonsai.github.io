"""Shrink photos and strip hidden data (including GPS location).

usage: python scripts/prepare_photos.py bonsai|art|for-sale|home
Reads photos-inbox/<name>/ and writes .jpg files to images/<name>/.
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageOps
from pillow_heif import register_heif_opener
import io

register_heif_opener()
LONG_EDGE = 1800
TYPES = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".tif", ".tiff", ".webp"}

if len(sys.argv) != 2 or sys.argv[1] not in {"bonsai", "art", "for-sale", "home"}:
    sys.exit(__doc__)
name = sys.argv[1]
root = Path(__file__).resolve().parent.parent
src, dst = root / "photos-inbox" / name, root / "images" / name
dst.mkdir(parents=True, exist_ok=True)

for path in sorted(src.iterdir()) if src.exists() else []:
    if path.suffix.lower() not in TYPES:
        continue
    out = dst / (re.sub(r"[^a-z0-9]+", "-", path.stem.lower()).strip("-") + ".jpg")
    if out.exists():
        print(f"skipped, already exists: {out.relative_to(root)}")
        continue
    im = ImageOps.exif_transpose(Image.open(path))
    icc = im.info.get("icc_profile")
    im = im.convert("RGB")
    if icc:  # iPhone photos use a wide colour profile; convert so paint colours stay true
        im = ImageCms.profileToProfile(
            im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
    im.thumbnail((LONG_EDGE, LONG_EDGE), Image.Resampling.LANCZOS)
    clean = Image.new("RGB", im.size)  # a new image carries no metadata
    clean.paste(im)
    clean.save(out, quality=84, progressive=True)
    print(f"{out.relative_to(root)}  {im.size[0]}x{im.size[1]}  {out.stat().st_size // 1024} KB")
