"""Build photo-derived flat region maps (color + binary silhouette with cuts) from a Blender reference.

Produces guides/<subject>/photo_{color,mask}.png at 1024x1024 for MOSS Color & Depth Control.
Semantic classes use HSV heuristics: bone/bright, chitin/orange, dark, skin.
"""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from extract_subject import extract

CONFIGS = {
    "model01": dict(file="prompt_01.png", crop=(30, 10, 759, 560), res=1024),
    "model02": dict(file="prompt_02.png", crop=(0, 30, 541, 578), res=1024),
}

# BGR colours used in the guide maps (and readable names for the prompt).
PALETTE = {
    "bone": (0, 230, 255),     # yellow
    "chitin": (255, 90, 200),  # pink/magenta
    "skin": (90, 235, 90),     # green
    "dark": (255, 140, 30),    # blue
}


def remove_axis_line(img, mask):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    # Blender green axis line is thin, saturated and green-yellow.
    axis = ((h >= 38) & (h <= 78) & (s > 75) & (v > 70)).astype(np.uint8) * 255
    axis = cv2.dilate(axis, np.ones((3, 3), np.uint8))
    m = cv2.bitwise_and(mask, cv2.bitwise_not(axis))
    return m


def square_canvas(img, mask, crop, res):
    x0, y0, x1, y1 = crop
    sub = img[y0:y1, x0:x1]
    m = mask[y0:y1, x0:x1]
    h, w = sub.shape[:2]
    s = (res - 48) / max(h, w)
    nw, nh = round(w * s), round(h * s)
    sub = cv2.resize(sub, (nw, nh), interpolation=cv2.INTER_CUBIC)
    m = cv2.resize(m, (nw, nh), interpolation=cv2.INTER_NEAREST)
    c = np.zeros((res, res, 3), np.uint8)
    cm = np.zeros((res, res), np.uint8)
    ox, oy = (res - nw) // 2, (res - nh) // 2
    c[oy:oy + nh, ox:ox + nw] = sub
    cm[oy:oy + nh, ox:ox + nw] = m
    return c, cm


def classify(smoothed):
    hsv = cv2.cvtColor(smoothed, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    cls = np.full(v.shape, 2, np.uint8)  # skin
    # orange/brown chitin: warm hue, moderate-high saturation
    cls[(h <= 26) & (s > 55)] = 1
    # bright desaturated/bone highlights
    cls[(v > 112) & ~((h <= 26) & (s > 105))] = 0
    # dark weapon/background-shadow areas
    cls[v < 52] = 3
    return cls


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for key, cfg in CONFIGS.items():
        if only and only != key:
            continue
        outdir = ROOT / "guides" / key
        outdir.mkdir(parents=True, exist_ok=True)
        img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
        mask = extract(ROOT / "refs" / cfg["file"])
        mask = remove_axis_line(img, mask)
        img, mask = square_canvas(img, mask, cfg["crop"], cfg["res"])
        # smooth the reference
        sm = cv2.bilateralFilter(img, 9, 65, 15)
        sm = cv2.bilateralFilter(sm, 9, 55, 15)
        sm = cv2.medianBlur(sm, 9)
        cls = classify(sm)
        # smooth labels inside mask with majority/median filter
        m_bin = (mask > 0).astype(np.uint8)
        clsm = cls.copy()
        for _ in range(2):
            med = cv2.medianBlur((clsm * 60).astype(np.uint8), 21)
            clsm = np.round(med.astype(np.float32) / 60).astype(np.uint8)
        # remove tiny class islands via majority in local window: heuristic erosion/dilation of each class
        for c in range(4):
            b = ((clsm == c) & (m_bin > 0)).astype(np.uint8) * 255
            b = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
            b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
            clsm[(m_bin > 0) & (b == 0) & (clsm == c)] = 0
        # Fill any unassigned foreground with skin
        clsm[(m_bin > 0) & (clsm == 0) & (cls != 0)] = 2
        clsm[(m_bin == 0)] = 255
        # edges from smoothed luminance and class boundaries
        gray = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)
        gblur = cv2.GaussianBlur(gray, (7, 7), 0)
        edges = cv2.Canny(gblur, 28, 75)
        # strong class boundaries
        cb = np.zeros_like(edges)
        for c in (1, 2, 3):
            b = ((clsm == c) & (m_bin > 0)).astype(np.uint8) * 255
            cnts, _ = cv2.findContours(b, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
            cv2.drawContours(cb, cnts, -1, 255, 5)
        edges = cv2.dilate(edges, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        cuts = cv2.bitwise_or(edges, cb)
        cuts = cv2.bitwise_and(cuts, cv2.dilate(mask, np.ones((3, 3), np.uint8)))
        # mask with cuts
        gmask = mask.copy()
        gmask[cuts > 0] = 0
        # color map with cuts
        names = ["bone", "chitin", "skin", "dark"]
        cmap = np.zeros((cfg["res"], cfg["res"], 3), np.uint8)
        for ci, name in enumerate(names):
            cmap[clsm == ci] = PALETTE[name]
        cmap[cuts > 0] = 0
        cmap[mask == 0] = 0
        # also save class index preview (same colours) and cleaned photo overlay for inspection
        cv2.imwrite(str(outdir / "photo_color.png"), cmap)
        cv2.imwrite(str(outdir / "photo_mask.png"), cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR))
        cv2.imwrite(str(outdir / "photo_smooth_ref.png"), sm)
        # stats
        for ci, name in enumerate(names):
            print(key, name, "frac_fg", round(float(((clsm == ci) & (m_bin > 0)).sum()) / max(1, int(m_bin.sum())), 3))
        print("wrote", outdir)


if __name__ == "__main__":
    main()
