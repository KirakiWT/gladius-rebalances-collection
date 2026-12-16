"""Guide v3: simplified real-model guide + authored clean head features (smooth beaked skull for model01,
helmet-like chitin crest with almond eye and fanged mandibles for model02)."""
from __future__ import annotations
import sys
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from make_photo_guide import PALETTE
from make_hybrid_guide import poly_mask, stroke

RES = 1024


def load_simple(key):
    d = ROOT / "guides" / key
    cmap = cv2.imread(str(d / "simple_color.png"))
    gmask = cv2.imread(str(d / "simple_mask.png"), cv2.IMREAD_GRAYSCALE)
    return cmap, gmask


def outer_silhouette(gmask, k=31):
    """Fill internal cut lines to recover the outer silhouette (for re-authoring head features)."""
    kk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    closed = cv2.morphologyEx(gmask, cv2.MORPH_CLOSE, kk)
    # fill small holes
    inv = (closed == 0).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(inv, 8)
    out = closed.copy()
    for i in range(1, n):
        x, y, w, h, area = stats[i]
        if area < 900:
            out[lab == i] = 255
    return out


def model01():
    key = "model01"
    cmap, gmask = load_simple(key)
    sil = outer_silhouette(gmask, 35)
    # restore head interior (fill gaps/cuts inside atom head)
    head = poly_mask([(548, 238), (588, 230), (625, 246), (650, 282), (652, 318), (644, 338), (634, 360),
                      (606, 390), (576, 388), (558, 362), (534, 336), (516, 306), (522, 270)])
    # head + neck connector are authored inside the true silhouette, so set them directly
    gmask[head > 0] = 255
    conn = poly_mask([(470, 280), (548, 260), (585, 340), (570, 395), (500, 390), (455, 330)])
    gmask[conn > 0] = 255
    cmap[head > 0] = PALETTE["chitin"]
    cmap[(conn > 0) & (head == 0)] = PALETTE["skin"]
    # restore some texture inside head if original had missing silhouette -> use dilated head intersect sil
    # cuts
    cuts = np.zeros((RES, RES), np.uint8)
    cv2.ellipse(cuts, (602, 271), (16, 7), -18, 0, 360, 255, 11, lineType=cv2.LINE_AA)
    # mouth seam only: closed beak, no open gap
    stroke(cuts, [(538, 318), (580, 326), (616, 330), (648, 322)], 10)
    stroke(cuts, [(642, 324), (647, 340)], 8)
    # crest plate lines across top of head
    stroke(cuts, [(462, 212), (512, 230), (560, 252), (604, 266)], 9)
    stroke(cuts, [(506, 200), (552, 220), (596, 244)], 8)
    # rear cheek groove
    stroke(cuts, [(548, 300), (566, 336), (590, 366)], 8)
    cuts = cv2.bitwise_and(cuts, (gmask > 0).astype(np.uint8) * 255)
    gmask[cuts > 0] = 0
    cmap[cuts > 0] = 0
    # re-fill cmap for any uncolored gmask pixels (avoid black holes)
    for _ in range(6):
        un = (gmask > 0) & (cmap.sum(2) == 0)
        if not un.any():
            break
        dil = cv2.dilate(cmap, np.ones((5, 5), np.uint8))
        cmap[un] = dil[un]
    save(key, cmap, gmask)


def model02():
    key = "model02"
    cmap, gmask = load_simple(key)
    sil = outer_silhouette(gmask, 35)
    # --- restore / paint the crest shell ---
    crest = poly_mask([(548, 164), (582, 136), (630, 128), (678, 146), (714, 182), (736, 224),
                       (737, 260), (716, 272), (690, 256), (668, 258), (652, 276), (626, 288),
                       (604, 300), (572, 292), (552, 266), (542, 214)])
    # clip to actual silhouette; where simple silhouette had gaps inside head, fill using convex-ish union
    head_area = poly_mask([(540, 130), (680, 130), (745, 230), (735, 285), (610, 310), (540, 270)])
    # crest polygon follows the real crest cap; set it directly so old guide cuts don't fragment it
    gmask[crest > 0] = 255
    cmap[crest > 0] = PALETTE["chitin"]
    # --- lower jaw with two fang points ---
    jaw = poly_mask([(630, 318), (648, 302), (660, 318), (674, 302), (688, 316), (704, 308),
                     (722, 320), (722, 346), (706, 368), (688, 362), (678, 344), (650, 344), (638, 330)])
    gmask[(jaw > 0)] = 255
    cmap[(jaw > 0)] = PALETTE["bone"]
    # --- black cuts ---
    cuts = np.zeros((RES, RES), np.uint8)
    # open mouth gap between crest lower edge and jaw
    mouth = poly_mask([(620, 290), (652, 278), (688, 282), (724, 278), (736, 266), (738, 292),
                       (724, 322), (704, 308), (688, 316), (674, 302), (660, 318), (648, 302), (630, 318), (614, 302)])
    cuts = cv2.bitwise_or(cuts, mouth)
    # eye slit inside crest
    cv2.ellipse(cuts, (689, 223), (21, 8), -14, 0, 360, 255, 11, lineType=cv2.LINE_AA)
    # crest lip line (crest edge above mouth)
    stroke(cuts, [(606, 292), (650, 278), (692, 280), (728, 272), (737, 260)], 10)
    # crest plate ridges: rear edge + brow ridge
    stroke(cuts, [(560, 170), (590, 176), (618, 200), (642, 222)], 9)
    stroke(cuts, [(640, 222), (670, 240), (700, 244), (730, 250)], 8)
    stroke(cuts, [(562, 190), (580, 232), (596, 272), (604, 298)], 9)
    # elegant front ridge near snout
    stroke(cuts, [(701, 250), (720, 254), (736, 258)], 7)
    # apply cuts inside head region + existing cuts elsewhere; mask must keep original silhouette outer bound
    cuts = cv2.bitwise_and(cuts, (gmask > 0).astype(np.uint8) * 255)
    # clear existing cmap colours within mouth/eye cuts
    gmask[cuts > 0] = 0
    cmap[cuts > 0] = 0
    for _ in range(8):
        un = (gmask > 0) & (cmap.sum(2) == 0)
        if not un.any():
            break
        dil = cv2.dilate(cmap, np.ones((5, 5), np.uint8))
        cmap[un] = dil[un]
    save(key, cmap, gmask)


def save(key, cmap, gmask):
    outdir = ROOT / "guides" / key
    cv2.imwrite(str(outdir / "v3_color.png"), cmap)
    cv2.imwrite(str(outdir / "v3_mask.png"), cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR))
    prev = np.hstack([cv2.resize(cmap, (512, 512), interpolation=cv2.INTER_AREA),
                      cv2.resize(cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR), (512, 512), interpolation=cv2.INTER_AREA)])
    cv2.imwrite(str(outdir / "v3_preview.png"), prev)
    print("wrote", key, "v3", "white frac", round(float((gmask > 0).mean()), 3))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "model01"):
        model01()
    if which in ("all", "model02"):
        model02()
