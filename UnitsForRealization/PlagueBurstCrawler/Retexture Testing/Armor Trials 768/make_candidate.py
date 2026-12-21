"""Build the localized preview candidate without a new diffusion generation.

Interior material comes from trial 2 (armor_heavy_d65.png). It is color-matched to the
source inside the painted-armor mask, blended through a soft inset mask so outer plate
borders/background keep the original pixels, and its cool dark paint-chip cast is
neutralized toward dark iron. No full-atlas file is written.
"""
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TRIAL = Path(__file__).resolve().parent
SRC = TRIAL / "source_crop.png"
T2 = TRIAL / "out" / "armor_heavy_d65.png"
OUT = TRIAL / "out" / "armor_candidate_locked.png"
MASK_OUT = TRIAL / "mask_armor_soft.png"

YELLOW = [
    (306, 8), (289, 48), (274, 88), (265, 128), (261, 192), (266, 256),
    (276, 320), (286, 384), (300, 448), (310, 512), (319, 576), (326, 640),
    (336, 704), (346, 758), (452, 758), (452, 704), (452, 640), (454, 576),
    (456, 512), (456, 448), (458, 384), (464, 320), (476, 256), (484, 192),
    (486, 128), (491, 88), (496, 48), (506, 8),
]
LEFT = [(6, 6), (204, 6), (214, 560), (220, 700), (208, 760), (6, 760)]


def main():
    src = Image.open(SRC).convert("RGB")
    t2 = Image.open(T2).convert("RGB")
    assert src.size == t2.size == (768, 768)
    s = np.asarray(src, dtype=np.float32) / 255.0
    r = np.asarray(t2, dtype=np.float32) / 255.0

    m = Image.new("L", (768, 768), 0)
    d = ImageDraw.Draw(m)
    d.polygon(YELLOW, fill=255)
    d.polygon(LEFT, fill=255)
    # stay inside actual painted pixels, inset from plate borders, then feather inward
    nonblack = s.max(axis=2) > 0.05
    mb = (np.asarray(m, dtype=np.float32) / 255.0) * nonblack
    m2 = Image.fromarray((mb * 255).astype(np.uint8), "L").filter(ImageFilter.MinFilter(7))
    alpha = np.asarray(m2.filter(ImageFilter.GaussianBlur(22)), dtype=np.float32) / 255.0
    alpha *= (s.max(axis=2) > 0.06)
    MASK_OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.rint(alpha * 255).astype(np.uint8), "L").save(MASK_OUT)
    core = alpha > 0.5

    corr = r.copy()
    for c in range(3):
        om, rm = float(r[..., c][core].mean()), float(s[..., c][core].mean())
        os_, rs = float(r[..., c][core].std()), float(s[..., c][core].std())
        if os_ < 0.004:
            corr[..., c] = r[..., c] + (rm - om)
        else:
            g = float(np.clip(rs / os_, 0.5, 2.0))
            corr[..., c] = (r[..., c] - om) * g + rm
    corr = np.clip(corr, 0.0, 1.0)

    # neutralise cool blue-black chips toward dark warm iron; leave bright highlights alone
    lum = 0.2126 * corr[..., 0] + 0.7152 * corr[..., 1] + 0.0722 * corr[..., 2]
    cool = (corr[..., 2] > corr[..., 0] * 1.12) & (corr[..., 2] > corr[..., 1] * 1.02) & (lum < 0.42)
    corr[..., 2][cool] = 0.45 * corr[..., 2][cool] + 0.55 * lum[cool]
    corr[..., 1][cool] = 0.80 * corr[..., 1][cool] + 0.20 * lum[cool]

    a = alpha[..., None]
    out = s * (1.0 - a) + corr * a
    out[alpha == 0] = s[alpha == 0]
    out_img = Image.fromarray(np.rint(np.clip(out, 0.0, 1.0) * 255.0).astype(np.uint8), "RGB")
    out_img.save(OUT)
    diff = np.abs(out - s) * 255.0
    print({
        "saved": str(OUT), "mask": str(MASK_OUT),
        "mae_all": round(float(diff.mean()), 4),
        "mae_core": round(float(diff[core].mean()), 4),
        "outside_max_diff": round(float(diff[alpha == 0].max()), 4),
        "cool_pixels_neutralized": int(cool.sum()),
    })


if __name__ == "__main__":
    main()
