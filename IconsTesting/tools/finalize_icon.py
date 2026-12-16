"""Convert a raw white-on-black icon render into a Gladius-ready 160x160 RGBA master.

- extracts ink from luminance (or accepts any non-black colour; colored pixels count as ink)
- removes tiny specks / fills tiny pinholes
- downsamples to 160x160 with anti-aliased alpha
- saves RGBA with pure white RGB + alpha (vanilla tinting convention)
- saves previews at 160 / 48 / 32 px on near-black and a Tyranid-brown tinted preview
Usage: finalize_icon.py RAW OUT_DIR NAME
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def ink_mask(raw: np.ndarray, thr: int = 84) -> np.ndarray:
    """Soft ink alpha (0..255) from white-on-black (or colored-on-black) render."""
    hsv = cv2.cvtColor(raw, cv2.COLOR_BGR2HSV)
    lum = cv2.cvtColor(raw, cv2.COLOR_BGR2GRAY).astype(np.float32)
    sat = hsv[:, :, 1].astype(np.float32)
    val = hsv[:, :, 2].astype(np.float32)
    # white/grey ink or saturated guide colours both count as foreground
    soft = np.maximum(lum, np.where(sat > 70, val, 0))
    # map [thr*0.55 .. thr*1.35] to 0..255 for anti-aliased edge
    lo, hi = thr * 0.55, thr * 1.35
    a = np.clip((soft - lo) / (hi - lo), 0, 1)
    return (a * 255).astype(np.uint8)


def clean_binary(raw: np.ndarray, thr: int = 84, min_area: int = 14, fill_hole: int = 20) -> np.ndarray:
    a = ink_mask(raw, thr)
    h, w = a.shape
    binm = (a > 127).astype(np.uint8)
    # remove small foreground specks (scaled by render size)
    scale = (h / 1024.0) ** 2
    min_a = max(3, int(round(min_area * scale)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(binm, 8)
    out = np.zeros_like(binm)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= min_a:
            out[lab == i] = 1
    # fill small holes
    inv = (out == 0).astype(np.uint8)
    n2, lab2, stats2, _ = cv2.connectedComponentsWithStats(inv, 4)
    fill_a = max(3, int(round(fill_hole * scale)))
    for i in range(1, n2):
        x, y, ww, hh, area = stats2[i]
        touches = x == 0 or y == 0 or x + ww == w or y + hh == h
        if not touches and area < fill_a:
            out[lab2 == i] = 1
    return out


def downsample_alpha(binm: np.ndarray, size: int = 160) -> np.ndarray:
    """Anti-aliased alpha via high-quality resampling of the 0/255 mask."""
    im = Image.fromarray((binm * 255).astype(np.uint8), mode="L")
    im = im.resize((size, size), Image.Resampling.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    # trim ringing and keep edges crisp
    a = np.clip((a - 24) * (255.0 / (232 - 24)), 0, 255)
    return a.astype(np.uint8)


def save_rgba(alpha: np.ndarray, path: Path) -> None:
    h, w = alpha.shape
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[:, :, :3] = 255
    rgba[:, :, 3] = alpha
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgba, mode="RGBA").save(path)


def preview_tile(alpha: np.ndarray, size: int, color=(255, 255, 255), bg=(11, 11, 12)) -> Image.Image:
    a = np.asarray(Image.fromarray(alpha, mode="L").resize((size, size), Image.Resampling.LANCZOS)).astype(np.float32) / 255.0
    canvas = np.zeros((size, size, 3), np.float32)
    canvas[:] = bg
    col = np.array(color, np.float32)
    canvas = canvas * (1 - a[..., None]) + col * a[..., None]
    return Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), mode="RGB")


def make_sheet(alpha: np.ndarray, out_path: Path, name: str) -> None:
    """Review sheet: 480 white on black, 160 native, 48 & 32 px, brown tint preview."""
    from PIL import ImageDraw, ImageFont
    W, H = 1120, 620
    sheet = Image.new("RGB", (W, H), (18, 19, 21))
    d = ImageDraw.Draw(sheet)
    try:
        f_big = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 26)
        f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 18)
        f_small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 14)
    except OSError:
        f_big = f = f_small = ImageFont.load_default()
    d.text((24, 16), name, fill=(240, 240, 236), font=f_big)
    # main 480 tile
    tile = preview_tile(alpha, 480)
    sheet.paste(tile, (24, 64))
    d.rectangle([24, 64, 24 + 479, 64 + 479], outline=(60, 62, 66))
    # native 160, tinted brown native, 48, 32
    x0 = 540
    d.text((x0, 64), "White, 160x160 (native)", fill=(190, 190, 185), font=f)
    tile160 = preview_tile(alpha, 160)
    sheet.paste(tile160, (x0, 94))
    d.rectangle([x0, 94, x0 + 159, 94 + 159], outline=(60, 62, 66))
    d.text((x0, 270), "Tyranid tint #8B4513, 160", fill=(190, 190, 185), font=f)
    tile_t = preview_tile(alpha, 160, color=(139, 69, 19), bg=(14, 14, 15))
    sheet.paste(tile_t, (x0, 300))
    d.rectangle([x0, 300, x0 + 159, 300 + 159], outline=(60, 62, 66))
    # 48, 32, 24 white
    small = [(48, 760, 300), (32, 836, 316), (24, 896, 324)]
    for s, x, y in small:
        d.text((x, y - 26), f"{s}px", fill=(160, 160, 155), font=f_small)
        sheet.paste(preview_tile(alpha, s), (x, y))
    # tinted small
    for s, x, y in [(48, 760, 420), (32, 836, 436)]:
        sheet.paste(preview_tile(alpha, s, color=(139, 69, 19), bg=(14, 14, 15)), (x, y))
    # metrics
    m = metrics(alpha)
    lines = [f"alpha bbox: {m['bbox']}", f"coverage 160px: {m['coverage160']:.3f}", f"coverage 32px: {m['coverage32']:.3f}",
             f"connected components: {m['components']}", f"edge touch: {m['edge_touch']}"]
    for i, line in enumerate(lines):
        d.text((x0, 500 + i * 20), line, fill=(170, 172, 175), font=f_small)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)


def metrics(alpha: np.ndarray) -> dict:
    m = alpha > 127
    ys, xs = np.where(m)
    bbox = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else [0, 0, 0, 0]
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    comps = int(sum(1 for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= 4))
    a32 = np.asarray(Image.fromarray(alpha, mode="L").resize((32, 32), Image.Resampling.LANCZOS))
    edge = bool(m[0, :].any() or m[-1, :].any() or m[:, 0].any() or m[:, -1].any())
    return {
        "bbox": bbox, "coverage160": round(float(m.mean()), 4), "coverage32": round(float((a32 > 96).mean()), 4),
        "components": comps, "edge_touch": edge, "white_px": int(m.sum()),
    }


def finalize(raw_path: str | Path, out_root: str | Path, name: str, thr: int = 84) -> dict:
    raw = cv2.imread(str(raw_path))
    assert raw is not None, raw_path
    binm = clean_binary(raw, thr=thr)
    alpha = downsample_alpha(binm, 160)
    out_root = Path(out_root)
    master = out_root / "Icons160" / f"{name}.png"
    save_rgba(alpha, master)
    sheet = out_root / "Previews" / f"{name}_sheet.png"
    make_sheet(alpha, sheet, name)
    # 1024 cleaned preview
    clean_path = out_root / "RawClean" / f"{name}_clean.png"
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray((binm * 255).astype(np.uint8), mode="L").convert("RGB").save(clean_path)
    met = metrics(alpha)
    met.update({"name": name, "raw": str(raw_path), "master": str(master), "sheet": str(sheet)})
    return met


if __name__ == "__main__":
    raw, out_root, name = sys.argv[1:4]
    thr = int(sys.argv[4]) if len(sys.argv) > 4 else 84
    print(json.dumps(finalize(raw, out_root, name, thr), ensure_ascii=False, indent=2))
