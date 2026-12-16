"""Build labeled contact sheets for visual review. Usage:
python contact_sheet.py OUT.png COLS CELL [--bg R,G,B] IMG [IMG ...]
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BG = (24, 24, 24)
FG = (235, 235, 235)


def font(size: int):
    for candidate in ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            pass
    return ImageFont.load_default()


def fit(im: Image.Image, cell: int) -> Image.Image:
    im = im.convert("RGBA")
    scale = min(cell / im.width, cell / im.height)
    new = (max(1, round(im.width * scale)), max(1, round(im.height * scale)))
    im = im.resize(new, Image.LANCZOS)
    canvas = Image.new("RGBA", (cell, cell), BG + (255,))
    canvas.alpha_composite(im, ((cell - im.width) // 2, (cell - im.height) // 2))
    return canvas.convert("RGB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("cols", type=int)
    ap.add_argument("cell", type=int)
    ap.add_argument("images", nargs="+")
    ap.add_argument("--label", action="store_true", help="draw short file labels")
    ap.add_argument("--width", type=int, default=None, help="sheet width; default cols*cell")
    args = ap.parse_args()

    f = font(15)
    label_h = 26 if args.label else 0
    pad = 6
    cell = args.cell
    cols = args.cols
    rows = (len(args.images) + cols - 1) // cols
    width = args.width or (cols * (cell + pad) + pad)
    height = rows * (cell + label_h + pad) + pad
    sheet = Image.new("RGB", (width, height), (12, 12, 12))
    draw = ImageDraw.Draw(sheet)
    for i, raw in enumerate(args.images):
        p = Path(raw)
        r, c = divmod(i, cols)
        x = pad + c * (cell + pad)
        y = pad + r * (cell + label_h + pad)
        try:
            im = Image.open(p)
            thumb = fit(im, cell)
            sheet.paste(thumb, (x, y))
        except Exception as exc:  # pragma: no cover
            draw.rectangle([x, y, x + cell, y + cell], outline=(120, 40, 40))
            draw.text((x + 4, y + 4), f"ERR {exc}"[:30], fill=(255, 120, 120), font=f)
        if args.label:
            label = p.parent.name + "/" + p.name if p.parent.name else p.name
            draw.text((x + 2, y + cell + 2), label[: max(10, cell // 8)], fill=FG, font=f)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.out)


if __name__ == "__main__":
    main()
