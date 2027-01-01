"""High-detail Aeldari Ranger icon aligned to the actual unit render.

Base silhouette: cleaned contour traced from AeldariRangerHero/RangerPreview.jpg
(src/ranger_silhouette.json, mapped into 160x160 space).
All interior ink work - hair channels, eyeliner/eye, brow, lips, face paint,
ear, gorget and embossed pauldron seams - is authored here to follow the
render's landmarks and mood (topknot, long lock, pointed ear, red lips, high
armoured collar), in the two-tone cut-paper language of Gladius icons.

Render:  python ArtistTesting/src/ranger_hero_hd.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from inkdraw import Canvas  # noqa: E402
from render import render_canvas, preview  # noqa: E402


def _silhouette_path() -> str:
    contours = json.loads((HERE / "ranger_silhouette.json").read_text(encoding="utf-8"))
    return " ".join(
        "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z" for pts in contours
    )


def build() -> Canvas:
    c = Canvas(160)

    # ============================================================ WHITE MASSES
    c.white(_silhouette_path())

    # Clean neck / gorget / chest block under the chin.
    c.white("""
    M 104 121
    L 126 120
    L 140 125
    L 154 130
    L 160 140
    L 160 160
    L 90 160
    L 92 140
    L 99 128 Z
    """)

    # Ear: dark backing rim + white pointed leaf in front of the hair.
    c.black("""
    M 96 68.5
    C 82 64 66 59.5 43 56.5
    C 51 68 66 83.5 92 95.5
    L 97 97 Z
    """)
    c.white("""
    M 93 71
    C 80 67.2 66 63.6 49.5 60.5
    C 56 69 69 81 93 91.5 Z
    """)

    # ============================================================ HAIR
    # --- Bun: tie band and two twisted-knot cuts
    c.bstroke([(51.5, 25), (65, 21), (79.5, 15)], [4.8, 4.4, 3.2], steps=24)
    c.bstroke([(47.5, 15), (55, 7.8), (66, 5.6)], [0.6, 2.8, 0.4], steps=18)
    c.bstroke([(53.5, 18.5), (61, 16.5), (68, 13.5)], [0.4, 2.2, 0.3], steps=12)

    # --- Cap: deep channels radiating from the tie toward the hairline
    c.bstroke([(70, 25), (60.5, 39), (55.5, 55), (56.5, 71)],
              [0.6, 3.2, 3.0, 0.8], steps=24)
    c.bstroke([(84, 22.5), (100, 29), (118, 39), (134, 51), (144.5, 62)],
              [0.6, 3.4, 3.2, 2.8, 0.6], steps=30)
    c.bstroke([(98, 25), (113, 32.5), (127, 43.5), (137.5, 54.5)],
              [0.4, 2.8, 2.6, 0.5], steps=24)
    c.bstroke([(74.5, 28), (68, 39), (65.5, 51)],
              [0.3, 1.8, 0.3], steps=14)
    # hairline boundary between the fringe and the face
    c.bstroke([(146, 64.5), (138, 68.5), (128, 74), (118, 79.5), (111.5, 83)],
              [0.5, 2.6, 3.0, 2.6, 1.4], steps=24)

    # --- Side lock: converging edge channels to a pointed tip + inner strands
    c.bstroke([(88, 23.5), (92, 40), (96, 60), (98, 82), (99, 104), (100, 122), (102.5, 139)],
              [0.6, 3.2, 3.8, 3.8, 3.4, 2.6, 0.6], steps=34)
    c.bstroke([(106, 23), (110, 40), (112, 60), (113, 82), (113, 102), (110.5, 120), (103, 139.5)],
              [0.6, 3.4, 4.0, 4.0, 3.6, 2.6, 0.6], steps=34)
    c.bstroke([(99.5, 34), (104, 54), (106.5, 76), (106.5, 98), (104.5, 118)],
              [0.3, 2.0, 1.8, 1.6, 0.3], steps=24)
    c.bstroke([(97.5, 58), (99.5, 80), (100, 102)],
              [0.2, 1.4, 0.2], steps=16)

    # --- Ear: curved cartilage ridge and small notch
    c.bstroke([(86, 79), (72, 72.5), (58, 65.5)], [0.5, 3.0, 0.5], steps=18)
    c.bstroke([(89, 86.5), (82, 82.5), (77, 76.5)], [0.4, 2.2, 0.4], steps=14)

    # ============================================================ FACE
    # --- Brow
    c.bstroke([(146, 79.2), (139, 77.4), (131, 78.4), (126.5, 80.4)],
              [0.6, 2.8, 2.6, 0.4], steps=20)
    # --- Eye: heavy liner mask, upswept wing, narrow sclera, iris and glint
    eye = [
        (146.6, 86.3),
        (142.0, 83.2),
        (136.0, 82.6),
        (126.0, 82.0),
        (131.8, 85.6),
        (138.0, 87.2),
        (144.4, 87.7),
    ]
    c.bblob(eye, tension=0.8)
    sclera = [
        (143.8, 85.8),
        (139.8, 84.4),
        (135.8, 84.5),
        (138.6, 86.0),
        (142.6, 86.9),
    ]
    c.wblob(sclera, tension=0.8)
    c.bblob([(142.0, 85.5), (140.4, 83.9), (138.4, 85.4), (140.2, 87.2)], tension=0.85)
    c.add("M 141.2 84.9 m -0.85 0 a 0.85 0.85 0 1 0 1.7 0 a 0.85 0.85 0 1 0 -1.7 0", "#ffffff")
    # subtle lower-lid line
    c.bstroke([(134.2, 89.6), (138, 90.2), (142, 89.7)], [0.2, 1.2, 0.2], steps=12)

    # --- Nose: bridge hint + nostril wing
    c.bstroke([(146.2, 87.4), (148.4, 92.5), (150.6, 98)],
              [0.2, 1.5, 1.0], steps=14)
    c.bstroke([(147.2, 103.4), (150.5, 102.6), (153.8, 101.4)],
              [0.5, 2.4, 0.5], steps=14)

    # --- Face paint: two bold ranger slashes on the cheek
    c.bstroke([(137, 91.5), (133, 100.5), (126, 112)], [0.8, 4.2, 0.4], steps=22)
    c.bstroke([(141, 96), (138, 104.5), (133.5, 113)], [0.4, 2.6, 0.3], steps=18)

    # --- Lips: dark lipstick mass with a sliver of light on the lower lip
    lips = [
        (140.6, 108.8),
        (144.2, 107.4),
        (148.2, 106.9),
        (151.4, 108.2),
        (152.2, 109.8),
        (151.9, 112.2),
        (150.0, 114.2),
        (146.2, 115.2),
        (142.2, 113.6),
        (140.3, 111.2),
    ]
    c.bblob(lips, tension=0.85)
    c.wstroke([(143.8, 111.8), (147.0, 112.2), (149.8, 111.5)], [0.3, 1.5, 0.3], steps=12)

    # --- Forehead rune-stone
    c.polygon([(140.5, 67.8), (143.6, 71.5), (140.5, 75.6), (137.4, 71.5)], "#000000")
    c.polygon([(140.5, 69.6), (141.9, 71.5), (140.5, 73.9), (139.1, 71.5)], "#ffffff")

    # ============================================================ ARMOUR
    # --- Dark separation under the jaw / gorget rim wrapping the neck
    c.bstroke([(146, 126.6), (139, 126.4), (132, 123.5), (126, 120.5)],
              [1.8, 3.2, 2.8, 1.4], steps=18)
    c.bstroke([(112.5, 96.5), (122, 102), (131, 108), (138, 117), (143.5, 124.5)],
              [1.0, 3.0, 3.2, 3.0, 2.2], steps=24)
    c.bstroke([(103, 128), (117, 132.5), (131, 137.5), (146, 141.5)],
              [1.2, 3.2, 3.0, 2.0], steps=22)
    c.bstroke([(121, 112.5), (125, 114), (128.5, 116)], [0.5, 2.4, 0.5], steps=8)
    c.bstroke([(122.5, 117), (126.5, 118.5), (130, 120.5)], [0.5, 2.2, 0.5], steps=8)

    # --- Rear gorget wing behind the ear
    c.bstroke([(48, 79), (58, 86), (70, 95), (82, 105.5)],
              [1.0, 2.8, 2.8, 1.4], steps=22)
    c.bstroke([(55, 93), (65, 101), (77, 111)],
              [0.5, 2.2, 0.6], steps=16)

    # --- Left pauldron: rim, embossed arcs, plate seams
    c.bstroke([(1, 117.5), (14, 112.5), (30, 110.5), (46, 113.5), (58, 121)],
              [1.0, 3.2, 3.0, 3.0, 1.8], steps=24)
    c.bstroke([(14, 128), (28, 122.5), (42, 124.5), (53, 132)],
              [0.6, 3.0, 2.8, 0.8], steps=20)
    c.bstroke([(21, 137.5), (32, 133), (43, 135.5)],
              [0.5, 2.4, 0.6], steps=14)
    c.bstroke([(57, 121), (66, 139), (73, 159)],
              [1.4, 3.8, 2.6], steps=18)
    c.bstroke([(37, 113), (43, 131), (46, 159)],
              [0.8, 3.0, 2.0], steps=16)

    # --- Right shoulder plate rim and embossed accent
    c.bstroke([(96, 138), (110, 142.5), (126, 144.5), (142, 148.5), (157, 153.5)],
              [1.2, 3.2, 3.0, 2.6, 1.4], steps=22)
    c.bstroke([(112, 152.5), (122, 148.5), (132, 152.5)],
              [0.5, 2.4, 0.6], steps=14)

    return c


if __name__ == "__main__":
    cv = build()
    name = "RangerHeroHD_v1"
    png = render_canvas(cv, name)
    preview(png, Path(__file__).resolve().parents[1] / "previews" / f"{name}_preview.png")
    print("rendered", png)
