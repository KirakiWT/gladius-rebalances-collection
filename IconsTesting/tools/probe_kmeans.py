"""Probe k-means posterization + edge structure for photo-derived icon guides."""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_subject import extract

OUT = ROOT / "inputs" / "probe_guides"
OUT.mkdir(parents=True, exist_ok=True)

CONFIGS = {
    "model01": dict(file="prompt_01.png", crop=(40, 20, 759, 560)),
    "model02": dict(file="prompt_02.png", crop=(0, 40, 541, 581)),
}


def make_square(img, mask, crop, size=1024):
    x0, y0, x1, y1 = crop
    sub = img[y0:y1, x0:x1].copy()
    m = mask[y0:y1, x0:x1].copy()
    h, w = sub.shape[:2]
    s = size / max(h, w)
    nw, nh = round(w * s), round(h * s)
    sub = cv2.resize(sub, (nw, nh), interpolation=cv2.INTER_CUBIC)
    m = cv2.resize(m, (nw, nh), interpolation=cv2.INTER_NEAREST)
    canvas = np.zeros((size, size, 3), np.uint8)
    maskc = np.zeros((size, size), np.uint8)
    ox, oy = (size - nw) // 2, (size - nh) // 2
    canvas[oy:oy + nh, ox:ox + nw] = sub
    maskc[oy:oy + nh, ox:ox + nw] = m
    canvas[maskc == 0] = 0
    return canvas, maskc


def main():
    for key, cfg in CONFIGS.items():
        img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
        mask = extract(ROOT / "refs" / cfg["file"])
        sq, m = make_square(img, mask, cfg["crop"])
        # smooth
        sm = cv2.bilateralFilter(sq, 9, 60, 15)
        sm = cv2.bilateralFilter(sm, 9, 50, 15)
        data = sm[m > 0].astype(np.float32)
        rng = np.random.default_rng(7)
        idx = rng.choice(len(data), size=min(60000, len(data)), replace=False)
        for K in (4, 6, 8):
            crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 1.0)
            _, labels, centers = cv2.kmeans(data[idx], K, None, crit, 5, cv2.KMEANS_PP_CENTERS)
            # assign all pixels to nearest center
            flat = sm.reshape(-1, 3).astype(np.float32)
            dist = ((flat[:, None, :] - centers[None, :, :]) ** 2).sum(2)
            lab = dist.argmin(1).reshape(sm.shape[:2])
            # sort clusters by luminance for stable vivid palette
            order = np.argsort(centers @ np.array([0.114, 0.587, 0.299]))
            palette = np.array([[0, 0, 0], [0, 230, 255], [255, 80, 180], [80, 255, 80], [255, 170, 40], [255, 255, 80], [255, 80, 80], [80, 160, 255], [200, 200, 200]], np.uint8)
            cmap = np.zeros_like(sq)
            for new_i, old_i in enumerate(order):
                cmap[(lab == old_i) & (m > 0)] = palette[1 + new_i]
            # edges
            gray = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 35, 90)
            edges = cv2.dilate(edges, np.ones((3, 3), np.uint8))
            cmap_e = cmap.copy(); cmap_e[edges > 0] = 0
            cmap_e = cv2.bitwise_and(cmap_e, cmap_e, mask=(m > 0).astype(np.uint8) * 255)
            mask_e = m.copy(); mask_e[edges > 0] = 0
            sheet = np.hstack([cv2.resize(x, (384, 384), interpolation=cv2.INTER_AREA) for x in (cmap, cmap_e, cv2.cvtColor(mask_e, cv2.COLOR_GRAY2BGR))])
            cv2.imwrite(str(OUT / f"{key}_k{K}.png"), sheet)
            print(key, K, "centers BGR", centers[order].astype(int).tolist())


if __name__ == "__main__":
    main()
