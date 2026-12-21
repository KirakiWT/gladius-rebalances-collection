"""Prepare 4x4 overlapping-free 1024px atlas zones (resized to 768 for inpaint) and zone masks."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FULL = Path(__file__).resolve().parent
SRC = FULL.parent / "textures" / "PlagueBurstCrawler_base_4096.png"
ZONES = FULL / "_work" / "zones"
ZONES.mkdir(parents=True, exist_ok=True)
SIZE = 768
SRC_TILE = 1024
GRID = 4
BORDER = 3


def main():
    src = Image.open(SRC).convert("RGB")
    meta = {}
    thumbs = []
    for r in range(GRID):
        for c in range(GRID):
            key = f"r{r}c{c}"
            zdir = ZONES / key
            zdir.mkdir(parents=True, exist_ok=True)
            box = (c * SRC_TILE, r * SRC_TILE, (c + 1) * SRC_TILE, (r + 1) * SRC_TILE)
            crop = src.crop(box).resize((SIZE, SIZE), Image.Resampling.LANCZOS)
            crop.save(zdir / "source_768.png")
            a = np.asarray(crop, dtype=np.float32) / 255.0
            fg = a.max(axis=2) > 0.045
            m = Image.fromarray((fg.astype(np.uint8) * 255), "L").filter(ImageFilter.MinFilter(3))
            arr = (np.asarray(m) > 127).copy()
            arr[:BORDER, :] = False
            arr[-BORDER:, :] = False
            arr[:, :BORDER] = False
            arr[:, -BORDER:] = False
            soft = Image.fromarray((arr.astype(np.uint8) * 255), "L").filter(ImageFilter.GaussianBlur(1.0))
            soft_arr = np.where(arr, np.asarray(soft), 0).astype(np.uint8)
            Image.fromarray(soft_arr, "L").save(zdir / "mask_zone.png")
            meta[key] = {
                "row": r, "col": c, "box_4096": list(box),
                "uv": [c / GRID, 1 - (r + 1) / GRID, (c + 1) / GRID, 1 - r / GRID],
                "mask_px": int((soft_arr > 32).sum()), "input_size": SIZE,
            }
            thumbs.append((key, crop))
            print(key, box, "mask_px", meta[key]["mask_px"])
    (ZONES / "zones_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    # overview contact sheet 4x4 at 256px
    cell = 256
    sheet = Image.new("RGB", (4 * cell + 5 * 6, 4 * cell + 5 * 22), (20, 21, 25))
    d = ImageDraw.Draw(sheet)
    for i, (key, im) in enumerate(thumbs):
        r, c = divmod(i, 4)
        x, y = 6 + c * (cell + 6), 20 + r * (cell + 22)
        sheet.paste(im.resize((cell, cell), Image.Resampling.LANCZOS), (x, y))
        d.text((x, y - 16), key, fill=(240, 240, 230))
    sheet.save(FULL / "_analysis" / "zones_source_sheet.png")


if __name__ == "__main__":
    main()
