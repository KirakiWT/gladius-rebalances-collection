"""Render an inkdraw Canvas to the exact Gladius icon format.

Output: 160x160 RGBA PNG (pure white RGB + antialiased alpha) and DDS DXT5
with 8 mip levels, matching the shipped icon headers.
"""
from __future__ import annotations

import struct
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
OUT = ROOT / "out"
WORK = ROOT / "work"


def _magick(*args: str) -> None:
    res = subprocess.run(["magick", *args], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"magick failed: {' '.join(args)}\n{res.stderr}")


def _dxt5_alpha_block(vals: list[int]) -> bytes:
    """Encode 16 alpha values (4x4, row-major) as one BC3 alpha block."""
    a0, a1 = max(vals), min(vals)
    out = bytearray([a0, a1])
    if a0 == a1:
        return bytes(out) + b"\x00" * 6
    levels = [a0, a1] + [((7 - i) * a0 + i * a1) // 7 for i in range(1, 7)]
    bits = 0
    for i, v in enumerate(vals):
        idx = min(range(8), key=lambda k: abs(levels[k] - v))
        bits |= idx << (3 * i)
    out += bits.to_bytes(6, "little")
    return bytes(out)


def _dxt5_mip(alpha: Image.Image) -> bytes:
    """Compress a square alpha plane to DXT5 (white RGB color blocks)."""
    w, h = alpha.size
    px = alpha.load()
    data = bytearray()
    for by in range((h + 3) // 4):
        for bx in range((w + 3) // 4):
            vals = []
            for y in range(4):
                for x in range(4):
                    sx = min(bx * 4 + x, w - 1)
                    sy = min(by * 4 + y, h - 1)
                    vals.append(px[sx, sy])
            data += _dxt5_alpha_block(vals)
            # RGB block: two identical white 565 endpoints, all indices 0
            data += struct.pack("<HHI", 0xFFFF, 0xFFFF, 0)
    return bytes(data)


def write_dds(alpha: Image.Image, dds_path: Path) -> None:
    """Write a 160x160 DXT5 DDS with the full 8-level mip chain."""
    size = alpha.size[0]
    assert alpha.size == (160, 160)
    header = struct.pack(
        "<4s7I11I2I4s5I5I",
        b"DDS ",
        124,            # dwSize
        0xA1007,        # dwFlags (as shipped Gladius icons)
        160, 160,       # height, width
        160 * 160,      # pitchOrLinearSize
        0,              # depth
        8,              # mipMapCount
        *([0] * 11),    # reserved
        32, 4, b"DXT5", # pixel format: size, flags, fourCC
        0, 0, 0, 0, 0,  # bitcount + masks
        0x401008,       # caps
        0, 0, 0, 0,     # caps2..4, reserved2
    )
    assert len(header) == 128, len(header)
    payload = bytearray()
    cur = alpha.convert("L")
    s = size
    while True:
        payload += _dxt5_mip(cur)
        if s == 1:
            break
        s = max(1, s // 2)
        cur = cur.resize((s, s), Image.Resampling.LANCZOS)
    dds_path.write_bytes(header + bytes(payload))


def render_canvas(canvas, name: str, render_px: int = 640, make_dds: bool = True) -> Path:
    SRC.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    svg_path = SRC / f"{name}.svg"
    svg_path.write_text(canvas.svg(render_px), encoding="utf-8")

    gray_hi = WORK / f"{name}_gray_{render_px}.png"
    gray = WORK / f"{name}_gray_160.png"
    _magick("-background", "black", str(svg_path), "-colorspace", "Gray", "-depth", "8", str(gray_hi))
    _magick(str(gray_hi), "-filter", "Lanczos", "-resize", "160x160", "-depth", "8", str(gray))

    a = Image.open(gray).convert("L")
    rgba = Image.new("RGBA", (160, 160), (255, 255, 255, 0))
    rgba.putalpha(a)
    png_path = OUT / f"{name}.png"
    rgba.save(png_path)

    if make_dds:
        write_dds(a, OUT / f"{name}.dds")
    return png_path


def preview(png_path: Path, preview_path: Path, zoom: int = 3) -> None:
    """Dark-tile preview: 160 original, 3x zoom, and 48/32 px UI-scale tiles."""
    preview_path.parent.mkdir(parents=True, exist_ok=True)
    icon = Image.open(png_path).convert("RGBA")
    tile = (27, 26, 22, 255)
    bg = (58, 55, 46, 255)
    W = 160 * zoom + 160 + 110 + 4 * 20
    H = max(160 * zoom, 300) + 40
    sheet = Image.new("RGB", (W, H), bg[:3])
    x = 20
    y = 20
    z = icon.resize((160 * zoom, 160 * zoom), Image.Resampling.NEAREST)
    zt = Image.new("RGB", z.size, tile[:3])
    zt.paste(z, (0, 0), z)
    sheet.paste(zt, (x, y))
    x += 160 * zoom + 20
    d = Image.new("RGB", (160, 160), tile[:3])
    d.paste(icon, (0, 0), icon)
    sheet.paste(d, (x, y))
    y2 = y + 180
    for s in (48, 32):
        t = icon.resize((s, s), Image.Resampling.LANCZOS)
        dd = Image.new("RGB", (s + 16, s + 16), tile[:3])
        dd.paste(t, (8, 8), t)
        sheet.paste(dd, (x, y2))
        y2 += s + 28
    sheet.save(preview_path)


if __name__ == "__main__":
    p = Path(sys.argv[1])
    preview(p, ROOT / "previews" / f"{p.stem}_preview.png")
