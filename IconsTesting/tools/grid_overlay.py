"""Save a 1024 guide-space reference view with coordinate grid for manual cut-line authoring."""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from extract_subject import extract
from make_photo_guide import CONFIGS, remove_axis_line, square_canvas


def main():
    for key, cfg in CONFIGS.items():
        img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
        mask = extract(ROOT / "refs" / cfg["file"])
        mask = remove_axis_line(img, mask)
        sq, m = square_canvas(img, mask, cfg["crop"], cfg["res"])
        outdir = ROOT / "guides" / key
        outdir.mkdir(parents=True, exist_ok=True)
        # cutout on dark background
        cut = sq.copy(); cut[m == 0] = (38, 28, 20)
        cv2.imwrite(str(outdir / "ref_cutout_1024.png"), cut)
        rgb = cv2.cvtColor(cut, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb).convert("RGBA")
        over = Image.new("RGBA", pil.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(over)
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
        except OSError:
            font = ImageFont.load_default()
        for x in range(0, 1025, 50):
            col = (0, 255, 255, 150) if x % 100 == 0 else (0, 255, 255, 70)
            d.line([(x, 0), (x, 1024)], fill=col, width=1)
            if x % 100 == 0:
                d.text((x + 3, 3), str(x), fill=(255, 255, 0, 255), font=font)
        for y in range(0, 1025, 50):
            col = (0, 255, 255, 150) if y % 100 == 0 else (0, 255, 255, 70)
            d.line([(0, y), (1024, y)], fill=col, width=1)
            if y % 100 == 0:
                d.text((3, y + 3), str(y), fill=(255, 255, 0, 255), font=font)
        Image.alpha_composite(pil, over).convert("RGB").save(outdir / "ref_grid_1024.png")
        print("wrote", key, cfg)


if __name__ == "__main__":
    main()
