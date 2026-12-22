"""Check content before publishing. Run from the repo root after `quarto render`.

Errors always fail. Leftover placeholders fail only with --final.
"""
import sys
from pathlib import Path

import yaml
from PIL import Image

errors, todo, codes = [], [], set()
for f in sorted(Path("data").glob("*.yml")):
    sale = f.stem.startswith("sale-")
    need = ["title", "image", "alt", "facts", "description"] + (["code", "price", "status"] if sale else [])
    for n, item in enumerate(yaml.safe_load(f.read_text()) or [], 1):
        where = f"{f} item {n}"
        errors += [f"{where}: missing {k}" for k in need if not item.get(k)]
        if item.get("image") and not Path(item["image"]).is_file():
            errors.append(f"{where}: no such file {item['image']}")
        if sale:
            if item.get("status") not in {"available", "reserved", "sold"}:
                errors.append(f"{where}: status must be available, reserved or sold")
            if item.get("code") in codes:
                errors.append(f"{where}: code {item['code']} is used twice")
            codes.add(item.get("code"))

for p in Path("images").rglob("*"):
    if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".heic"}:
        if p.suffix.lower() == ".heic":
            errors.append(f"{p}: browsers cannot show HEIC, run prepare_photos.py")
            continue
        if Image.open(p).getexif():
            errors.append(f"{p}: contains hidden metadata, run prepare_photos.py")
        if p.stat().st_size > 1_500_000:
            errors.append(f"{p}: over 1.5 MB, run prepare_photos.py")

for f in [Path("_quarto.yml"), *Path(".").glob("*.qmd"), *Path("data").glob("*.yml")]:
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if any(w in line for w in ("PLACEHOLDER", "EMAIL_ADDRESS", "$000", "placeholder-", "portrait.svg")):
            todo.append(f"{f}:{n}: {line.strip()[:70]}")

print("\n".join(["ERRORS:"] + errors if errors else ["No errors."]))
print("\n".join([f"\nSTILL TO FILL IN ({len(todo)}):"] + todo if todo else ["No placeholders left."]))
sys.exit(bool(errors or (todo and "--final" in sys.argv)))
