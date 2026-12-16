"""Crop + upscale helper. Usage: crop_zoom.py IN OUT x0 y0 x1 y1 [scale]"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image

args = sys.argv[1:]
src, dst = Path(args[0]), Path(args[1])
x0, y0, x1, y1 = map(int, args[2:6])
scale = float(args[6]) if len(args) > 6 else 2.0
im = Image.open(src).convert("RGB")
c = im.crop((x0, y0, x1, y1))
c = c.resize((round(c.width * scale), round(c.height * scale)), Image.LANCZOS)
dst.parent.mkdir(parents=True, exist_ok=True)
c.save(dst)
print(dst, c.size)
