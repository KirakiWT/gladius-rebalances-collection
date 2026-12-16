"""Build a UI-scale comparison strip: our white icons in near-black tiles at 64, 42 and 32 px, with labels.
Usage: make_ui_mock.py OUT.png NAME=ICON160 [NAME=ICON160 ...]
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np

out = Path(sys.argv[1])
items = [a.split("=", 1) for a in sys.argv[2:]]
try:
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 18)
    fs = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 14)
except OSError:
    f = fs = ImageFont.load_default()

W = 60 + len(items) * 230
H = 520
sheet = Image.new("RGB", (W, H), (21, 22, 24))
d = ImageDraw.Draw(sheet)
d.text((24, 16), "Gladius UI-scale check (white master on dark tile)", fill=(238, 236, 228), font=f)


def tile(alpha_img: Image.Image, size: int, white=True, bg=(9, 9, 10)):
    a = alpha_img.resize((size, size), Image.Resampling.LANCZOS)
    arr = np.asarray(a).astype(np.float32) / 255.0
    col = np.array((242, 242, 238) if white else (139, 69, 19), np.float32)
    base = np.zeros((size, size, 3), np.float32) + np.array(bg, np.float32)
    comp = base * (1 - arr[..., None]) + col * arr[..., None]
    return Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8), "RGB")


rows = [(64, 70), (44, 210), (34, 330), (26, 430)]
for i, (name, path) in enumerate(items):
    x = 30 + i * 230
    icon = Image.open(path).convert("RGBA").getchannel("A")
    d.text((x, 50), name, fill=(230, 228, 220), font=f)
    for size, y in rows:
        t = tile(icon, size)
        sheet.paste(t, (x, y))
        d.rectangle([x, y, x + size - 1, y + size - 1], outline=(55, 56, 58))
        d.text((x + size + 8, y + size // 2 - 7), f"{size}px", fill=(150, 152, 155), font=fs)
    # tinted 44
    t = tile(icon, 44, white=False, bg=(16, 15, 14))
    sheet.paste(t, (x + 120, 210))

out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out)
print(out, sheet.size)
