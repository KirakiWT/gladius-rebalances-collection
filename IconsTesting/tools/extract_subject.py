"""Extract the creature cutout from the uniform-gray Blender reference screenshots."""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def extract(path: Path, debug: Path | None = None) -> np.ndarray:
    img = cv2.imread(str(path))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    # Blender viewport background = neutral gray (64) with neutral grid lines.
    neutral_bg = (s < 15) & (v > 52) & (v < 142)
    fg = (~neutral_bg).astype(np.uint8) * 255
    # remove grid fragments and red cursor dot: small components
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fg, 8)
    if n > 1:
        # keep largest component, plus any component >= 2% of it that touches it after dilation? Keep largest only.
        idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        keep = (lab == idx).astype(np.uint8) * 255
        # Recover islands (quill tips/hands) near the main body: components larger than 150 px within 12 px of main
        dilated = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
        for i in range(1, n):
            if i == idx:
                continue
            area = stats[i, cv2.CC_STAT_AREA]
            if area < 120:
                continue
            comp = (lab == i).astype(np.uint8) * 255
            if (dilated[comp > 0] > 0).mean() > 0.1:
                keep = cv2.bitwise_or(keep, comp)
        fg = keep
    # close small internal holes from neutral pixels inside body
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, k)
    # fill only small enclosed holes (keep large background gaps between limbs)
    inv = (fg == 0).astype(np.uint8)
    n2, lab2, stats2, _ = cv2.connectedComponentsWithStats(inv, 8)
    for i in range(1, n2):
        x, y, w, h, area = stats2[i]
        touches = x == 0 or y == 0 or x + w == fg.shape[1] or y + h == fg.shape[0]
        if not touches and area < 350:
            fg[lab2 == i] = 255
    if debug is not None:
        prev = img.copy()
        prev[fg == 0] = (180, 0, 180)
        cv2.imwrite(str(debug), prev)
    return fg


if __name__ == "__main__":
    for name in ["prompt_01.png", "prompt_02.png"]:
        p = ROOT / "refs" / name
        fg = extract(p, ROOT / "inputs" / f"cutout_probe_{p.stem}.png")
        print(name, "fg area", int((fg > 0).sum()), "bbox", cv2.boundingRect(fg))
