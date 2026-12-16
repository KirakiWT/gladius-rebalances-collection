"""Hybrid guide builder for model02 (Hormagaunt): clean photo silhouette + authored bold cuts and flat semantic regions.

We author the icon as a clean cut-paper stencil of the reference model:
- silhouette derived from the Blender screenshot cutout (with manual cleanup polygons for grid/axis artifacts)
- functional black cuts (eye slit, open mouth, quill/plate/talon separations, armor trim) drawn in guide space
- flat semantic region colours (yellow bone/talons/quills, pink chitin crest/plates, green skin, blue dark parts)
Writes guides/model02/hybrid_{color,mask}.png and previews.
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

RES = 1024


def poly_mask(points):
    m = np.zeros((RES, RES), np.uint8)
    cv2.fillPoly(m, [np.array(points, np.int32)], 255, lineType=cv2.LINE_AA)
    return m


def stroke(mask, points, thickness=10, closed=False):
    pts = np.array(points, np.int32).reshape(-1, 1, 2)
    cv2.polylines(mask, [pts], closed, 255, thickness, lineType=cv2.LINE_AA)


def smooth_contour(mask, eps=3.0, blur=3):
    """Simplify mask boundary and round it slightly."""
    m = cv2.GaussianBlur(mask, (blur * 2 + 1, blur * 2 + 1), 0)
    m = (m > 127).astype(np.uint8) * 255
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = np.zeros_like(m)
    for c in cnts:
        if cv2.contourArea(c) < 80:
            continue
        ap = cv2.approxPolyDP(c, eps, True)
        cv2.fillPoly(out, [ap], 255, lineType=cv2.LINE_AA)
    return out


def thick_curve(pts, t0, t1):
    """Tapered polyline mask (thickness interpolated t0→t1), guide-space pixels."""
    out = np.zeros((RES, RES), np.uint8)
    pts = np.array(pts, np.float32)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    L = seg.sum()
    n = max(12, int(L / 6))
    cum = np.concatenate([[0], np.cumsum(seg)])
    ts = np.linspace(0, L, n)
    xs = np.interp(ts, cum, pts[:, 0]); ys = np.interp(ts, cum, pts[:, 1])
    for i in range(n):
        r = (t0 * (1 - i / (n - 1)) + t1 * (i / (n - 1))) / 2
        cv2.circle(out, (int(round(xs[i])), int(round(ys[i]))), max(1, int(round(r))), 255, -1, lineType=cv2.LINE_AA)
    return out


def build_model02():
    cfg = CONFIGS["model02"]
    img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
    mask = extract(ROOT / "refs" / cfg["file"])
    mask = remove_axis_line(img, mask)
    sq, m = square_canvas(img, mask, cfg["crop"], RES)
    # ---- silhouette cleanup -------------------------------------------------
    sil = m.copy()
    # erase background checker/grid strips in the gap between torso and raised talon / neck
    erase = np.zeros_like(sil)
    for pts in [
        [(560, 330), (630, 310), (625, 360), (590, 430), (560, 520), (520, 560), (500, 545), (530, 470), (548, 400)],
        [(468, 640), (500, 620), (540, 600), (540, 665), (500, 700), (470, 690)],
        [(440, 880), (470, 900), (470, 960), (430, 960)],
        [(800, 930), (840, 950), (820, 990), (790, 980)],
    ]:
        cv2.fillPoly(erase, [np.array(pts, np.int32)], 255)
    sil[erase > 0] = 0
    # fill holes in torso / lower body that came from neutral pixels
    fill = np.zeros_like(sil)
    cv2.fillPoly(fill, [np.array([(360, 470), (480, 470), (520, 560), (480, 640), (360, 630), (330, 540)], np.int32)], 255)
    cv2.fillPoly(fill, [np.array([(70, 760), (420, 790), (760, 800), (790, 900), (660, 970), (360, 930), (40, 940)], np.int32)], 255)
    sil[fill > 0] = 255
    sil = cv2.morphologyEx(sil, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    sil = smooth_contour(sil, eps=3.5, blur=2)

    # ---- semantic colour regions (flat, bold) --------------------------------
    # base colours are derived from the smoothed photo inside the silhouette;
    # keep only large clean regions and quantize to 4 IDs.
    sm = cv2.bilateralFilter(sq, 9, 65, 15)
    sm = cv2.bilateralFilter(sm, 9, 55, 15)
    sm = cv2.medianBlur(sm, 9)
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    cls = np.full(v.shape, 2, np.uint8)  # skin-green
    cls[(h <= 27) & (s > 62)] = 1        # chitin-pink (warm orange/brown)
    cls[(v > 112) & ~((h <= 27) & (s > 108))] = 0  # bone-yellow
    cls[v < 55] = 3                      # dark-blue
    cls[sil == 0] = 0
    # smooth class map with big median, then bool mask
    clsm = cls.copy()
    for _ in range(2):
        med = cv2.medianBlur((clsm * 70).astype(np.uint8), 31)
        clsm = np.round(med.astype(np.float32) / 70).astype(np.uint8)
    # remove small islands per class
    cleaned = np.zeros_like(clsm)
    for c in range(4):
        b = ((clsm == c) & (sil > 0)).astype(np.uint8) * 255
        n, lab, stats, _ = cv2.connectedComponentsWithStats(b, 8)
        keep = np.zeros_like(b)
        for i in range(1, n):
            if stats[i, cv2.CC_STAT_AREA] >= 1800:
                keep[lab == i] = 255
        keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
        keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
        cleaned[keep > 0] = c
    # any remaining silhouette pixel set to skin
    clsm = cleaned
    clsm[(sil > 0) & (clsm == 0) & (cls == 0)] = 0
    clsm[(sil > 0) & (clsm == 0) & (cls != 0)] = cls[(sil > 0) & (clsm == 0) & (cls != 0)]
    # fallback for leftover unassigned: nearest via dilated majority -> just skin
    # (skip pixels whose class is 0 deliberately if they are bone; but 0 is also bone ID in palette! use 10 as unassigned)
    # NB: palette class 0 = bone, so we need explicit unassigned handling; rebuilt below.

    # Simpler + deterministic flat regions: paint large authored shapes over photo-derived classes.
    # Fill everything skin-green first, then add bone-yellow and chitin-pink regions from class map.
    cls_id = np.full((RES, RES), 2, np.uint8)
    # map cleaned classes: 0=bone,1=chitin,2=skin,3=dark, 255/other=unassigned
    for c in (0, 1, 3):
        b = ((clsm == c) & (sil > 0)).astype(np.uint8) * 255
        if c in (0, 1):
            # only trust very large smooth patches of bone/chitin from photo
            b2 = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
            b2 = cv2.morphologyEx(b2, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (29, 29)))
            cls_id[b2 > 0] = c

    # ---- authored clean regions (override, flat polygons) ---------------------
    # Bone-yellow talons and quills are explicitly shaped for clean icon masses.
    # Quills (fan sweeping back-left from the skull): four long tapered blades.
    def thick_curve(pts, t0, t1):
        """tapered polyline mask (thickness interpolated t0→t1)."""
        out = np.zeros((RES, RES), np.uint8)
        pts = np.array(pts, np.float32)
        # resample along curve
        seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
        L = seg.sum()
        n = max(12, int(L / 6))
        cum = np.concatenate([[0], np.cumsum(seg)])
        ts = np.linspace(0, L, n)
        xs = np.interp(ts, cum, pts[:, 0]); ys = np.interp(ts, cum, pts[:, 1])
        for i in range(n):
            r = (t0 * (1 - i / (n - 1)) + t1 * (i / (n - 1))) / 2
            cv2.circle(out, (int(round(xs[i])), int(round(ys[i]))), max(1, int(round(r))), 255, -1, lineType=cv2.LINE_AA)
        return out

    quills = [
        ([(150, 120), (250, 100), (360, 92), (470, 100), (540, 130)], 2, 26),
        ([(96, 248), (210, 195), (330, 160), (450, 148), (530, 160)], 2, 26),
        ([(132, 280), (230, 238), (330, 210), (430, 198), (505, 205)], 2, 24),
        ([(222, 305), (300, 268), (380, 245), (455, 235)], 2, 20),
    ]
    for pts, t0, t1 in quills:
        qm = thick_curve(pts, t0, t1)
        # clip to silhouette and paint bone, with thin black separation lines after
        cls_id[(qm > 0) & (sil > 0)] = 0

    # Foreground giant talon (sweeps from left across the bottom to a curved tip at right):
    # convert to BONE along its blade; base/handle stays blue/dark.
    talon_poly = np.zeros((RES, RES), np.uint8)
    cv2.fillPoly(talon_poly, [np.array([
        (150, 765), (300, 775), (470, 790), (620, 795), (690, 735), (735, 705),
        (760, 740), (770, 800), (805, 840), (825, 900), (815, 965), (775, 1010),
        (690, 1024), (660, 980), (650, 905), (560, 880), (430, 855), (300, 850),
        (150, 870), (70, 850), (80, 790)
    ], np.int32)], 255, lineType=cv2.LINE_AA)
    cls_id[(talon_poly > 0) & (sil > 0)] = 0

    # Raised second talon (mid-right): bone blade
    talon2 = thick_curve([(540, 565), (650, 540), (760, 500), (825, 475)], 14, 18)
    tip2 = poly_mask([(760, 450), (810, 445), (835, 490), (805, 545), (780, 510), (800, 485), (770, 490)])
    cls_id[((talon2 > 0) | (tip2 > 0)) & (sil > 0)] = 0

    # Head crest (chitin-pink): armoured helmet-like plate over the skull
    crest = poly_mask([(552, 160), (585, 138), (635, 128), (690, 150), (722, 190), (736, 232),
                       (735, 265), (710, 270), (690, 255), (680, 232), (655, 220), (625, 235),
                       (610, 270), (588, 292), (565, 280), (550, 220), (547, 185)])
    cls_id[(crest > 0) & (sil > 0)] = 1
    # lower jaw (bone)
    jaw = poly_mask([(640, 295), (690, 290), (720, 310), (726, 342), (708, 366), (690, 360), (678, 338), (650, 338), (638, 315)])
    cls_id[(jaw > 0) & (sil > 0)] = 0
    # shoulder plate (chitin-pink)
    shoulder = poly_mask([(280, 295), (345, 265), (410, 260), (465, 282), (500, 328), (500, 392), (470, 438), (420, 452), (360, 430), (318, 385), (296, 340)])
    cls_id[(shoulder > 0) & (sil > 0)] = 1
    # torso chest strap / abdomen chitin (pink)
    chest = poly_mask([(215, 440), (270, 432), (330, 452), (420, 468), (480, 488), (455, 530), (380, 552), (300, 570), (220, 545), (190, 490)])
    cls_id[(chest > 0) & (sil > 0)] = 1

    # Dark blue parts: weapon grip/haft of foreground talon, raised blade base, some shadow blocks
    handle = poly_mask([(40, 735), (170, 750), (185, 800), (175, 865), (60, 900), (20, 870), (28, 780)])
    cls_id[(handle > 0) & (sil > 0)] = 3
    hilt2 = poly_mask([(555, 548), (640, 528), (652, 562), (575, 592)])
    cls_id[(hilt2 > 0) & (sil > 0)] = 3
    # thigh/legs armor patches pink
    thigh = poly_mask([(120, 620), (220, 580), (320, 585), (400, 620), (450, 670), (400, 730), (300, 755), (190, 740), (120, 690)])
    cls_id[(thigh > 0) & (sil > 0)] = 1

    # ---- black cut lines (key negative spaces) --------------------------------
    cuts = np.zeros((RES, RES), np.uint8)
    # eye slit on the crest
    cv2.ellipse(cuts, (689, 228), (20, 9), -12, 0, 360, 255, 12, lineType=cv2.LINE_AA)
    # mouth opening between upper skull and lower jaw (black gap polygon)
    mouth = poly_mask([(626, 287), (660, 278), (702, 282), (724, 300), (706, 308), (672, 305), (650, 315), (632, 310)])
    cuts = cv2.bitwise_or(cuts, mouth)
    # crest lower edge / cheek plate separation
    stroke(cuts, [(552, 190), (575, 188), (605, 225), (615, 265), (610, 290)], 10)
    stroke(cuts, [(560, 175), (595, 165), (640, 168), (675, 190)], 8)
    # crest front lip line above mouth
    stroke(cuts, [(640, 262), (675, 268), (706, 262), (730, 260)], 9)
    # quill separation gaps: cut along base of quills, plus slits between
    stroke(cuts, [(392, 112), (455, 130), (520, 170)], 9)
    stroke(cuts, [(365, 158), (432, 174), (488, 200)], 9)
    stroke(cuts, [(330, 204), (405, 215), (462, 232)], 9)
    stroke(cuts, [(300, 250), (378, 262), (428, 270)], 9)
    # shoulder plate contour
    stroke(cuts, [(280, 295), (318, 320), (360, 380), (400, 430), (450, 440)], 11)
    stroke(cuts, [(300, 340), (350, 350), (420, 360), (480, 370)], 8)
    # shoulder band / arm cut
    stroke(cuts, [(190, 350), (225, 390), (255, 430)], 9)
    # torso strap and chest lines
    stroke(cuts, [(210, 445), (300, 462), (390, 470), (470, 492), (505, 525)], 12)
    stroke(cuts, [(250, 540), (340, 555), (430, 540)], 9)
    stroke(cuts, [(280, 600), (350, 620), (420, 600)], 8)
    # foreground talon: separation edge from body, and a bold line near its upper edge
    stroke(cuts, [(180, 742), (300, 756), (430, 768), (560, 780), (650, 778), (700, 750)], 13)
    stroke(cuts, [(690, 760), (724, 790), (745, 850), (760, 910), (748, 970), (710, 1000)], 9)
    # talon base joint (left handle)
    stroke(cuts, [(175, 742), (195, 800), (175, 862)], 12)
    stroke(cuts, [(85, 755), (78, 820), (90, 875)], 8)
    # raised talon separation from torso/hand and inner edge line
    stroke(cuts, [(540, 585), (640, 562), (740, 525), (820, 505)], 10)
    stroke(cuts, [(790, 520), (780, 550)], 8)
    # hand fingers (claw holding raised blade)
    stroke(cuts, [(438, 600), (470, 625), (510, 600)], 8)
    stroke(cuts, [(455, 572), (490, 588), (520, 570)], 8)
    # leg/torso separation and knee line
    stroke(cuts, [(115, 700), (200, 740), (300, 760), (400, 730)], 11)
    stroke(cuts, [(330, 858), (322, 910), (330, 960)], 10)
    # armor plate accent on thigh
    stroke(cuts, [(230, 640), (310, 650), (370, 680)], 8)

    # keep only silhouette area; cut lines punch through the icon
    cuts = cv2.bitwise_and(cuts, (sil > 0).astype(np.uint8) * 255)
    gmask = sil.copy(); gmask[cuts > 0] = 0
    # remove tiny silhouette speckles
    gmask = cv2.morphologyEx(gmask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

    # ---- build maps -----------------------------------------------------------
    names = ["bone", "chitin", "skin", "dark"]
    cmap = np.zeros((RES, RES, 3), np.uint8)
    for ci, name in enumerate(names):
        cmap[cls_id == ci] = PALETTE[name]
    cmap[gmask == 0] = 0
    # re-add anti-aliased cut lines cleanly: hard threshold cut lines on map
    cmap[cuts > 127] = 0

    outdir = ROOT / "guides" / "model02"
    outdir.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(outdir / "hybrid_color.png"), cmap)
    cv2.imwrite(str(outdir / "hybrid_mask.png"), cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR))
    # previews
    prev = np.hstack([cv2.resize(cmap, (512, 512), interpolation=cv2.INTER_AREA),
                      cv2.resize(cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR), (512, 512), interpolation=cv2.INTER_AREA)])
    cv2.imwrite(str(outdir / "hybrid_preview.png"), prev)
    print("wrote hybrid guide", outdir, "white frac", round(float((gmask > 0).mean()), 3))


def build_model01():
    cfg = CONFIGS["model01"]
    img = cv2.imread(str(ROOT / "refs" / cfg["file"]))
    mask = extract(ROOT / "refs" / cfg["file"])
    mask = remove_axis_line(img, mask)
    sq, m = square_canvas(img, mask, cfg["crop"], RES)

    # ---- silhouette: photo cutout cleaned + authored fills ----------------
    sil = m.copy()
    fill = np.zeros_like(sil)
    # fill torso/chest holes between arms and shoulder
    for pts in [
        [(255, 455), (430, 450), (495, 560), (430, 620), (330, 625), (245, 545)],
        [(60, 600), (340, 600), (430, 660), (410, 770), (380, 870), (420, 1000), (75, 1000), (45, 860), (55, 720)],
        [(10, 530), (140, 540), (150, 570), (10, 575)],
        [(355, 665), (460, 665), (495, 715), (390, 725)],
    ]:
        cv2.fillPoly(fill, [np.array(pts, np.int32)], 255)
    sil[fill > 0] = 255
    # remove stray disconnected islands/grid lines by opening
    sil = cv2.morphologyEx(sil, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    sil = cv2.morphologyEx(sil, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    # close bottom edge filled silhouette cleanly
    sil = smooth_contour(sil, eps=3.0, blur=3)

    # ---- flat semantic region base ----------------------------------------
    cls_id = np.full((RES, RES), 2, np.uint8)  # skin-green

    def paint(poly, cid, use=None):
        pm = poly_mask(poly)
        area = sil if use is None else use
        cls_id[(pm > 0) & (area > 0)] = cid
        return pm

    # --- quills / crest spines (bone-yellow, back of skull) ---
    for pts, t0, t1 in [
        ([(138, 232), (270, 205), (400, 192), (500, 198), (560, 224)], 2, 24),
        ([(36, 306), (180, 268), (310, 235), (430, 218), (520, 228)], 2, 22),
        ([(64, 362), (170, 318), (280, 280), (370, 258), (455, 250)], 2, 18),
    ]:
        qm = thick_curve(pts, t0, t1)
        cls_id[(qm > 0) & (sil > 0)] = 0

    # --- head group ---
    # skull / snout (bone-yellow): from brow to hooked beak
    head = poly_mask([(548, 238), (588, 230), (625, 246), (650, 282), (652, 318), (643, 337), (633, 360),
                      (605, 392), (573, 388), (554, 355), (530, 332), (508, 300), (518, 262)])
    cls_id[(head > 0) & (sil > 0)] = 0
    # armoured crest plates over top of skull (chitin-pink)
    crest = poly_mask([(438, 198), (500, 194), (552, 214), (590, 238), (560, 262), (515, 266), (475, 240), (445, 222)])
    cls_id[(crest > 0) & (sil > 0)] = 1
    # neck / back of jaw (green skin)
    neck = poly_mask([(455, 300), (520, 285), (552, 330), (560, 392), (500, 430), (460, 395)])
    cls_id[(neck > 0) & (sil > 0)] = 2

    # --- big shoulder plate (chitin-pink, round shield shape) ---
    shoulder = poly_mask([(302, 245), (358, 242), (405, 270), (430, 330), (420, 392), (376, 420),
                          (332, 402), (300, 350), (284, 295)])
    cls_id[(shoulder > 0) & (sil > 0)] = 1

    # --- shoulder / upper arm (green skin), left of plate ---
    arm_upper = poly_mask([(92, 310), (190, 300), (286, 315), (294, 372), (255, 420), (170, 432), (100, 400), (78, 355)])
    cls_id[(arm_upper > 0) & (sil > 0)] = 2

    # --- torso / chest (green skin) with orange-brown bib plates (pink) ---
    torso = poly_mask([(250, 395), (380, 400), (450, 365), (512, 390), (505, 480), (465, 560), (390, 590), (300, 560), (245, 480)])
    cls_id[(torso > 0) & (sil > 0)] = 2
    bib = poly_mask([(452, 372), (490, 380), (500, 450), (468, 520), (430, 560), (380, 568), (382, 515), (426, 470), (444, 418)])
    cls_id[(bib > 0) & (sil > 0)] = 1
    rib = poly_mask([(302, 452), (372, 430), (440, 442), (452, 490), (418, 535), (350, 552), (292, 525), (282, 482)])
    cls_id[(rib > 0) & (sil > 0)] = 1

    # --- forearm guard / striped hand holding gun (chitin-pink) ---
    guard = poly_mask([(165, 470), (230, 432), (298, 452), (322, 515), (342, 580), (318, 626), (250, 640), (175, 610), (150, 535)])
    cls_id[(guard > 0) & (sil > 0)] = 1

    # --- left weapon haft / forearm bone blade (dark-blue mechanical grip + pink hand) ---
    haft = poly_mask([(10, 540), (165, 555), (300, 590), (365, 618), (345, 665), (250, 650), (120, 620), (10, 595)])
    cls_id[(haft > 0) & (sil > 0)] = 3
    grip = poly_mask([(130, 575), (230, 590), (280, 625), (260, 660), (170, 640), (125, 610)])
    cls_id[(grip > 0) & (sil > 0)] = 0

    # --- fleshborer gun body (dark-blue mechanical mass) ---
    gun = poly_mask([(346, 566), (424, 550), (500, 574), (566, 600), (646, 624), (660, 655),
                     (615, 668), (520, 650), (455, 660), (396, 670), (350, 646)])
    cls_id[(gun > 0) & (sil > 0)] = 3
    # hex chamber (bone): white hexagon plate with black bolt in center
    hexm = np.zeros((RES, RES), np.uint8)
    cv2.circle(hexm, (414, 614), 30, 255, -1, lineType=cv2.LINE_AA)
    cls_id[(hexm > 0) & (sil > 0)] = 0

    # --- claw hand gripping barrel (bone-yellow fingers) ---
    claw = poly_mask([(652, 640), (700, 620), (748, 634), (786, 668), (780, 706), (740, 722), (690, 710), (650, 680)])
    cls_id[(claw > 0) & (sil > 0)] = 0
    # --- blade clamp (dark-blue) ---
    clamp = poly_mask([(778, 676), (860, 686), (932, 700), (962, 728), (944, 758), (872, 750), (788, 726)])
    cls_id[(clamp > 0) & (sil > 0)] = 3
    # --- bone blade tip (bone-yellow) curving down ---
    blade = poly_mask([(805, 862), (842, 760), (882, 748), (894, 782), (878, 842), (848, 898), (822, 868)])
    cls_id[(blade > 0) & (sil > 0)] = 0

    # --- lower body / legs (green skin with pink thigh plate) ---
    legs = poly_mask([(60, 620), (180, 640), (300, 650), (390, 680), (410, 780), (370, 900), (372, 1024), (80, 1024), (48, 880), (58, 740)])
    cls_id[(legs > 0) & (sil > 0)] = 2
    thigh = poly_mask([(85, 690), (165, 665), (240, 700), (255, 780), (210, 845), (130, 855), (78, 795)])
    cls_id[(thigh > 0) & (sil > 0)] = 1
    # lower shin guard pink
    shin = poly_mask([(70, 890), (160, 875), (250, 905), (245, 1000), (80, 1000)])
    cls_id[(shin > 0) & (sil > 0)] = 1

    # ---- black cut lines ---------------------------------------------------
    cuts = np.zeros((RES, RES), np.uint8)
    # head: eye socket, crest plate lines, beak split, lower jaw line, cheek line
    cv2.ellipse(cuts, (603, 272), (15, 7), -18, 0, 360, 255, 10, lineType=cv2.LINE_AA)
    stroke(cuts, [(466, 214), (520, 238), (565, 260), (600, 268), (638, 282)], 8)
    stroke(cuts, [(529, 300), (560, 318), (600, 329), (646, 322)], 11)
    stroke(cuts, [(560, 336), (595, 352), (628, 356), (648, 338)], 9)
    stroke(cuts, [(535, 250), (528, 285), (540, 320)], 8)
    # quills separation from crest/shoulder
    stroke(cuts, [(380, 214), (448, 208), (490, 216)], 9)
    stroke(cuts, [(330, 258), (410, 242), (470, 244)], 9)
    # shoulder plate rim + inner arc
    stroke(cuts, [(302, 248), (290, 305), (318, 365), (360, 405), (410, 398), (430, 345)], 11)
    stroke(cuts, [(330, 275), (372, 290), (400, 330), (392, 365), (358, 375), (332, 340)], 8)
    # shoulder/arm cut line along top of upper arm
    stroke(cuts, [(100, 320), (190, 310), (270, 325), (292, 360)], 9)
    # upper arm / torso separation
    stroke(cuts, [(250, 405), (300, 420), (350, 430)], 10)
    # bib edge + rib lines
    stroke(cuts, [(455, 378), (432, 435), (392, 490), (378, 548)], 11)
    stroke(cuts, [(470, 390), (490, 450), (472, 505)], 8)
    stroke(cuts, [(300, 460), (282, 495), (292, 535), (345, 555)], 9)
    stroke(cuts, [(330, 468), (318, 505), (330, 540)], 7)
    # forearm guard bands (striped plates)
    stroke(cuts, [(168, 500), (245, 478), (312, 512)], 10)
    stroke(cuts, [(158, 555), (235, 535), (320, 575)], 10)
    stroke(cuts, [(185, 600), (255, 590), (332, 610)], 9)
    # torso / guard separation and gun top edge
    stroke(cuts, [(230, 448), (275, 505), (300, 575), (318, 620)], 10)
    stroke(cuts, [(342, 592), (420, 575), (500, 598), (590, 628), (648, 640)], 12)
    stroke(cuts, [(392, 636), (460, 632), (530, 646), (610, 655)], 8)
    # gun stock / grip lines
    stroke(cuts, [(350, 640), (330, 680), (290, 700)], 10)
    stroke(cuts, [(130, 610), (230, 625), (300, 655)], 8)
    # hex chamber ring + bolt
    cv2.circle(cuts, (414, 614), 34, 255, 9, lineType=cv2.LINE_AA)
    cv2.circle(cuts, (414, 614), 8, 255, -1, lineType=cv2.LINE_AA)
    # claw hand fingers
    stroke(cuts, [(656, 652), (692, 676), (740, 688)], 8)
    stroke(cuts, [(672, 630), (705, 652), (760, 668)], 8)
    stroke(cuts, [(714, 710), (756, 700), (778, 674)], 8)
    # blade clamp edge + blade inner line
    stroke(cuts, [(790, 694), (870, 698), (942, 718)], 9)
    stroke(cuts, [(850, 760), (880, 800), (858, 860), (838, 878)], 8)
    # legs / knee separation from gun & torso
    stroke(cuts, [(250, 650), (320, 675), (395, 690)], 11)
    stroke(cuts, [(90, 685), (160, 670), (235, 705), (258, 780)], 10)
    stroke(cuts, [(130, 860), (220, 848), (280, 880)], 9)
    stroke(cuts, [(250, 880), (248, 940), (240, 1000)], 10)

    cuts = cv2.bitwise_and(cuts, (sil > 0).astype(np.uint8) * 255)
    gmask = sil.copy(); gmask[cuts > 0] = 0
    gmask = cv2.morphologyEx(gmask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))

    names = ["bone", "chitin", "skin", "dark"]
    cmap = np.zeros((RES, RES, 3), np.uint8)
    for ci, name in enumerate(names):
        cmap[cls_id == ci] = PALETTE[name]
    cmap[gmask == 0] = 0
    cmap[cuts > 127] = 0
    # Any white silhouette pixels that lost class colour -> skin-green
    unclass = (gmask > 0) & (cmap.sum(2) == 0)
    cmap[unclass] = PALETTE["skin"]

    outdir = ROOT / "guides" / "model01"
    outdir.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(outdir / "hybrid_color.png"), cmap)
    cv2.imwrite(str(outdir / "hybrid_mask.png"), cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR))
    prev = np.hstack([cv2.resize(cmap, (512, 512), interpolation=cv2.INTER_AREA),
                      cv2.resize(cv2.cvtColor(gmask, cv2.COLOR_GRAY2BGR), (512, 512), interpolation=cv2.INTER_AREA)])
    cv2.imwrite(str(outdir / "hybrid_preview.png"), prev)
    print("wrote hybrid guide", outdir, "white frac", round(float((gmask > 0).mean()), 3))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "model02"):
        build_model02()
    if which in ("all", "model01"):
        build_model01()
