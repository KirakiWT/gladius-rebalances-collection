"""Photo-derived SIMPLIFIED guide (v2): real model silhouette/regions, downscaled + simplified for bold icons.

Pipeline: cutout mask -> downsample to LOW px -> smooth/clean -> silhouette + 4 semantic classes -> upsample 1024
-> flat region colours + thick black class boundaries + a few authored functional cuts (eye, mouth, key joints).
This preserves the true model outline while removing Canny noise that made v1 too busy.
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
from make_photo_guide import CONFIGS, PALETTE, remove_axis_line, square_canvas
from make_hybrid_guide import poly_mask, stroke

RES = 1024


def simplify_mask(mask, low=160, med=5, open_k=3, close_k=5):
    small = cv2.resize(mask, (low, low), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (med, med), 0)
    _, small = cv2.threshold(small, 110, 255, cv2.THRESH_BINARY)
    small = cv2.morphologyEx(small, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (open_k, open_k)))
    small = cv2.morphologyEx(small, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close_k, close_k)))
    up = cv2.resize(small, (RES, RES), interpolation=cv2.INTER_CUBIC)
    _, up = cv2.threshold(up, 127, 255, cv2.THRESH_BINARY)
    return up


def simplify_classes(img, mask, low=160):
    """Returns low-res label map upsampled to RES with clean large regions."""
    small_img = cv2.resize(img, (low, low), interpolation=cv2.INTER_AREA)
    small_m = cv2.resize(mask, (low, low), interpolation=cv2.INTER_NEAREST)
    sm = cv2.bilateralFilter(small_img, 7, 65, 9)
    sm = cv2.medianBlur(sm, 5)
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0].astype(np.int32), hsv[:, :, 1].astype(np.int32), hsv[:, :, 2].astype(np.int32)
    cls = np.full(v.shape, 2, np.uint8)          # skin-green
    cls[(h <= 27) & (s > 62)] = 1                 # chitin-pink
    cls[(v > 112) & ~((h <= 27) & (s > 108))] = 0  # bone-yellow
    cls[v < 55] = 3                               # dark-blue
    # smooth labels at low-res
    for _ in range(2):
        med = cv2.medianBlur((cls * 60).astype(np.uint8), 7)
        cls = np.round(med.astype(np.float32) / 60).astype(np.uint8)
    # remove tiny islands per class at low-res
    out = np.full(cls.shape, 2, np.uint8)
    for c in (0, 1, 3):
        b = (cls == c).astype(np.uint8) * 255
        n, lab, stats, _ = cv2.connectedComponentsWithStats(b, 8)
        keep = np.zeros_like(b)
        for i in range(1, n):
            if stats[i, cv2.CC_STAT_AREA] >= 28:
                keep[lab == i] = 255
        keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        out[keep > 0] = c
    return out


def upsample_labels(low_labels):
    up = cv2.resize(low_labels, (RES, RES), interpolation=cv2.INTER_NEAREST)
    return up


def region_boundaries(label_map):
    b = np.zeros((RES, RES), np.uint8)
    for c in range(4):
        m = (label_map == c).astype(np.uint8) * 255
        cnts, _ = cv2.findContours(m, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        cv2.drawContours(b, cnts, -1, 255, 7)
    return b


def model02_manual_cuts(cuts):
    # mouth opening
    mouth = poly_mask([(626, 284), (668, 276), (706, 284), (728, 300), (708, 310), (670, 305), (648, 314), (630, 306)])
    cuts = cv2.bitwise_or(cuts, mouth)
    # eye slit
    cv2.ellipse(cuts, (688, 226), (22, 9), -12, 0, 360, 255, 11, lineType=cv2.LINE_AA)
    # crest lip line + cheek border
    stroke(cuts, [(552, 190), (578, 186), (605, 226), (616, 264), (606, 286)], 9)
    stroke(cuts, [(640, 264), (680, 270), (712, 266), (732, 258)], 8)
    return cuts


def model01_manual_cuts(cuts):
    cv2.ellipse(cuts, (603, 272), (16, 7), -18, 0, 360, 255, 10, lineType=cv2.LINE_AA)
    stroke(cuts, [(532, 300), (560, 320), (602, 330), (648, 322)], 11)
    stroke(cuts, [(560, 338), (598, 354), (630, 357), (648, 338)], 8)
    return cuts


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key in ("model02", "model01"):
        if which not in ("all", key):
            continue
        cfg = CONFIGS[key]
        img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
        mask = extract(ROOT / "refs" / cfg["file"])
        mask = remove_axis_line(img, mask)
        sq, m = square_canvas(img, mask, cfg["crop"], RES)
        # manual erase/fill similar to hybrid
        if key == "model02":
            erase = np.zeros_like(m)
            for pts in [
                [(560, 330), (630, 310), (625, 360), (590, 430), (560, 520), (520, 560), (500, 545), (530, 470), (548, 400)],
                [(468, 640), (500, 620), (540, 600), (540, 665), (500, 700), (470, 690)],
                [(800, 930), (840, 950), (820, 990), (790, 980)],
            ]:
                cv2.fillPoly(erase, [np.array(pts, np.int32)], 255)
            m[erase > 0] = 0
            fill = np.zeros_like(m)
            cv2.fillPoly(fill, [np.array([(360, 470), (480, 470), (520, 560), (480, 640), (360, 630), (330, 540)], np.int32)], 255)
            m[fill > 0] = 255
            sil = simplify_mask(m, low=150, med=5, open_k=3, close_k=5)
        else:
            sil = m.copy()
            fill = np.zeros_like(sil)
            for pts in [
                [(255, 455), (430, 450), (495, 560), (430, 620), (330, 625), (245, 545)],
                [(60, 600), (340, 600), (430, 660), (410, 770), (380, 870), (420, 1000), (75, 1000), (45, 860), (55, 720)],
                [(10, 530), (140, 540), (150, 570), (10, 575)],
                [(355, 665), (460, 665), (495, 715), (390, 725)],
            ]:
                cv2.fillPoly(fill, [np.array(pts, np.int32)], 255)
            sil[fill > 0] = 255
            sil = simplify_mask(sil, low=150, med=5, open_k=3, close_k=5)
        # low-res semantic labels
        low = 150
        lbl_low = simplify_classes(sq, cv2.resize(sil, (low, low), interpolation=cv2.INTER_NEAREST), low=low)
        # Keep background separate: labels outside sil not painted anyway.
        lbl = upsample_labels(lbl_low)
        # smooth label islands a bit more at full res
        lbl = cv2.medianBlur((lbl * 60).astype(np.uint8), 15)
        lbl = np.round(lbl.astype(np.float32) / 60).astype(np.uint8)
        cuts = region_boundaries(lbl)
        cuts = cv2.dilate(cuts, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        if key == "model02":
            cuts = model02_manual_cuts(cuts)
        else:
            cuts = model01_manual_cuts(cuts)
        # keep boundary cuts inside silhouette and don't erase outer contour
        inner = cv2.erode(sil, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        cuts = cv2.bitwise_and(cuts, (sil > 0).astype(np.uint8) * 255)
        gmask = sil.copy()
        gmask[cuts > 127] = 0
        gmask = cv2.morphologyEx(gmask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        n, lab, stats, _ = cv2.connectedComponentsWithStats((gmask > 0).astype(np.uint8), 8)
        for i in range(1, n):
            if stats[i, cv2.CC_STAT_AREA] < 250:
                gmask[lab == i] = 0
        names = ["bone", "chitin", "skin", "dark"]
        cmap = np.zeros((RES, RES, 3), np.uint8)
        for ci, name in enumerate(names):
            cmap[lbl == ci] = PALETTE[name]
        cmap[gmask == 0] = 0
        cmap[cuts > 127] = 0
        # ensure no uncoloured black holes inside mask: fill uncoloured mask pixels with dominant nearby color via dilate loop
        for _ in range(8):
            un = (gmask > 0) & (cmap.sum(2) == 0)
            if not un.any():
                break
            dil = cv2.dilate(cmap, np.ones((5, 5), np.uint8))
            cmap[un] = dil[un]
        outdir = ROOT / "guides" / key
        outdir.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(outdir / "simple_color.png"), cmap)
        cv2.imwrite(str(outdir / "simple_mask.png"), cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR))
        prev = np.hstack([cv2.resize(cmap, (512, 512), interpolation=cv2.INTER_AREA),
                          cv2.resize(cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR), (512, 512), interpolation=cv2.INTER_AREA)])
        cv2.imwrite(str(outdir / "simple_preview.png"), prev)
        print("wrote simple guide", key, "white frac", round(float((gmask > 0).mean()), 3))


if __name__ == "__main__":
    main()
