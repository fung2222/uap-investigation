#!/usr/bin/env python3
"""Convert context images to WebP (for page use) and make JPEG OG copies.

Run from repo root:
    python3 v2/tools/optimise_images.py [--remove-originals]

It reads v2/data/media.json `context_images[*].file`, writes a .webp next to
each image (max width 1600), writes v2/assets/images/og/<id>.jpg (max width
1200, for og:image), updates the `file` field and, with --remove-originals,
deletes the original jpg/png from the repo (a copy can be kept in a backup
folder before running).
"""
import json
import os
import sys

from PIL import Image

RESAMPLE = getattr(getattr(Image, "Resampling", Image), "LANCZOS")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # v2/
MEDIA = os.path.join(ROOT, "data", "media.json")
OG_DIR = os.path.join(ROOT, "assets", "images", "og")


def main():
    remove_orig = "--remove-originals" in sys.argv
    media = json.load(open(MEDIA, encoding="utf-8"))
    os.makedirs(OG_DIR, exist_ok=True)
    changed = 0
    for im in media.get("context_images", []):
        f = im.get("file")
        if not f:
            continue
        src = os.path.join(ROOT, f)
        if not os.path.exists(src):
            print("missing:", f)
            continue
        base, _ext = os.path.splitext(src)
        webp = base + ".webp"
        img = Image.open(src)
        w, h = img.size
        if w > 1600:
            img = img.resize((1600, round(h * 1600 / w)), RESAMPLE)
        if img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGBA")
        else:
            img = img.convert("RGB")
        img.save(webp, "WEBP", quality=80, method=4)
        # OG copy (JPEG, most social crawlers handle JPEG reliably)
        og = os.path.join(OG_DIR, im["id"] + ".jpg")
        ogimg = Image.open(src).convert("RGB")
        w, h = ogimg.size
        if w > 1200:
            ogimg = ogimg.resize((1200, round(h * 1200 / w)), RESAMPLE)
        ogimg.save(og, quality=78, optimize=True)
        new_rel = os.path.splitext(f)[0] + ".webp"
        if im["file"] != new_rel:
            im["file"] = new_rel
            changed += 1
        if remove_orig and os.path.abspath(src) != os.path.abspath(webp):
            os.remove(src)
    json.dump(media, open(MEDIA, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(MEDIA, "a", encoding="utf-8").write("\n")
    print("updated", changed, "context image refs -> webp; OG copies in", OG_DIR)


if __name__ == "__main__":
    main()
