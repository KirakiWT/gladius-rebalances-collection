"""Aeldari Ranger hero icon, enriched pass (mood + detail) over v4 structure.

Same clean-sheet composition as ranger_remaster.py, enriched with finer hair
strands, arched brow / larger iris / lashes, fuller lips, ear cuff, embossed
gorget and pauldron details. 160x160, pure white RGB + alpha.

Render:  python ArtistTesting/src/ranger_hero_hd2.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from inkdraw import Canvas  # noqa: E402
from render import render_canvas, preview  # noqa: E402


def build() -> Canvas:
    c = Canvas(160)

    # ============================================================ WHITE MASSES
    c.white("""
    M 40 34
    C 56 28 78 28.5 96 35.5
    C 112 42 125 55 132 70
    C 134.5 74.5 136.5 80 136.2 85
    C 136 87 135 88.6 135.6 90.6
    L 139.2 115.8
    C 139.7 117.2 138.2 118.4 135.6 119
    L 132 120.4
    L 130.4 122.8
    L 133.8 124.6
    C 134.6 125.6 133.8 126.7 132 127.2
    L 129.6 127.8
    C 131 129 132.4 130.4 132 131.7
    C 131.4 133.2 129.5 134 127.4 134.6
    L 127.4 136.8
    C 127.6 140.2 125.3 142.4 121 142.7
    C 115 143 108 140.2 101 135.6
    C 103 141 108 147 114 151
    C 118 153.5 122 157 124 160
    L 18 160
    C 18 146 20 134 24 124
    C 28 114 30 104 28 94
    C 24 82 22 68 28 54
    C 31 45 35 38 40 34 Z
    """)

    c.white("""
    M 13.5 25.5
    C 12.5 14.5 23.5 6.5 37 6.5
    C 50 6.5 60.5 13.5 61.5 24
    C 62.5 34.5 54 43 41.5 44.5
    C 28.5 46 15 38 13.5 25.5 Z
    """)

    c.black("""
    M 74 78
    C 58 74 42 71 20 71
    C 26 78.5 38 88.5 52 98
    C 60 103.5 68 109 75 114 Z
    """)
    c.white("""
    M 71 81.5
    C 57 77.5 43 75 25.5 74
    C 31 80.5 41 88.5 53 96.5
    C 60 101 66 105 72 109.5 Z
    """)

    # ============================================================ BLACK CUTS
    # --- Bun: tie band + swirl + small crease
    c.bstroke([(25, 40.5), (40, 33.5), (56.5, 26.5)], [5.2, 4.6, 3.4], steps=24)
    c.bstroke([(27.5, 33), (21.5, 23), (27, 13.5), (36, 10)], [0.4, 3.0, 2.4, 0.3], steps=20)
    c.bstroke([(40, 28), (48, 22.5), (57, 21)], [0.3, 1.6, 0.3], steps=12)

    # --- Hair cap: main channels + finer strands
    c.bstroke([(44, 42), (58, 39), (74, 40.5), (88, 48)],
              [0.5, 3.4, 3.2, 0.6], steps=22)
    c.bstroke([(36, 44.5), (28, 56), (29, 68)],
              [0.4, 3.2, 0.5], steps=18)
    c.bstroke([(93, 50), (105, 55), (116, 63), (126, 70), (131.5, 74)],
              [0.5, 3.0, 3.0, 2.6, 0.4], steps=22)
    c.bstroke([(132, 74.5), (123, 77.2), (112, 81.5), (99, 87), (82, 94.5)],
              [0.4, 2.8, 3.2, 3.0, 1.4], steps=24)
    # parallel fringe strands (mood / hair texture)
    c.bstroke([(98, 52), (110, 57), (121, 64), (129, 70)],
              [0.3, 2.0, 1.8, 0.4], steps=18)
    c.bstroke([(92, 58), (101, 61.5), (110, 67)],
              [0.2, 1.6, 0.3], steps=12)
    c.bstroke([(54, 48), (47, 61), (45, 77)],
              [0.3, 1.8, 0.3], steps=14)
    c.bstroke([(74, 45), (68, 57), (66, 68)],
              [0.2, 1.5, 0.3], steps=12)

    # --- Side lock: channels + inner strands + strand accent
    c.bstroke([(86, 46), (76.5, 64), (69.5, 86), (69, 110), (75, 134), (86, 152), (93, 160)],
              [0.5, 3.2, 3.8, 3.6, 3.2, 2.6, 2.0], steps=34)
    c.bstroke([(93, 46), (86, 64), (80, 84), (78, 102), (80, 122), (88, 142), (97, 160)],
              [0.5, 3.2, 3.8, 3.8, 3.4, 3.0, 2.2], steps=34)
    c.bstroke([(86.5, 55), (79.5, 74), (75.5, 96), (77, 117), (83, 136)],
              [0.3, 2.2, 2.0, 1.8, 0.3], steps=24)
    c.bstroke([(90.5, 62), (85, 82), (82.5, 102), (84, 121)],
              [0.2, 1.5, 1.4, 0.3], steps=20)
    c.bstroke([(72, 100), (69.5, 118), (73, 138)],
              [0.2, 1.4, 0.3], steps=14)

    # --- Ear: two cartilage ridges, lobe notch and tiny cuff ring
    c.bstroke([(63, 93), (52, 88), (41, 82), (34, 78.5)],
              [0.5, 3.2, 2.6, 0.4], steps=20)
    c.bstroke([(60, 99.5), (50, 94.5), (41, 89)],
              [0.3, 1.8, 0.4], steps=14)
    c.bstroke([(67, 103), (61, 99), (56.5, 93)],
              [0.4, 2.4, 0.4], steps=14)
    c.add("M 49.5 105.5 m -3.2 0 a 3.2 3.2 0 1 0 6.4 0 a 3.2 3.2 0 1 0 -6.4 0", "#000000")
    c.add("M 49.5 105.5 m -1.3 0 a 1.3 1.3 0 1 0 2.6 0 a 1.3 1.3 0 1 0 -2.6 0", "#ffffff")

    # --- Brow: arched, tapering to the temple
    c.bstroke([(134.6, 88.8), (124, 86.4), (112, 86.6), (105.5, 88.4)],
              [0.4, 3.2, 2.6, 0.4], steps=22)
    # --- Eye: bold lash mask, upswept lashes, white sclera, larger iris
    eye = [
        (133.8, 97.3),
        (129.5, 92.7),
        (122.0, 91.0),
        (112.0, 91.0),
        (100.5, 88.2),
        (104.5, 93.3),
        (111.0, 96.5),
        (119.0, 98.5),
        (127.2, 99.5),
    ]
    c.bblob(eye, tension=0.8)
    c.bstroke([(103.2, 94.6), (98.5, 93.8)], [1.9, 0.3], steps=8)
    c.bstroke([(107.2, 96.4), (102.5, 96.6)], [1.5, 0.3], steps=8)
    sclera = [
        (128.6, 96.2),
        (123.0, 93.8),
        (115.0, 93.1),
        (108.0, 92.6),
        (112.0, 95.0),
        (119.0, 96.5),
        (125.5, 97.4),
    ]
    c.wblob(sclera, tension=0.8)
    c.bblob([(125.6, 95.1), (122.6, 93.0), (119.2, 95.0), (122.4, 97.3)], tension=0.85)
    c.add("M 123.6 94.2 m -1.0 0 a 1.0 1.0 0 1 0 2.0 0 a 1.0 1.0 0 1 0 -2.0 0", "#ffffff")
    # upper lid crease and lower lid hint
    c.bstroke([(130, 90.0), (120, 89.0), (110, 89.8)], [0.2, 1.1, 0.2], steps=14)
    c.bstroke([(111, 99.0), (118, 100.4), (125, 101.0)], [0.2, 1.0, 0.2], steps=12)

    # --- Nostril
    c.bstroke([(128.5, 119.2), (132.5, 118.0), (136.2, 116.4)], [0.4, 2.5, 0.4], steps=14)

    # --- Face paint: two sleek ranger slashes on the cheek
    c.bstroke([(114, 105), (109, 114), (102, 123)], [0.8, 4.2, 0.4], steps=20)
    c.bstroke([(118.5, 109.5), (114.5, 117), (110.5, 123.5)], [0.3, 2.2, 0.3], steps=14)

    # --- Lips: dark upper lip + fuller lower-lip shadow
    c.bblob([
        (120.4, 126.2),
        (124.8, 124.2),
        (128.4, 124.0),
        (131.4, 124.6),
        (133.3, 125.4),
        (133.2, 126.2),
        (130.0, 126.1),
        (125.8, 126.0),
        (121.8, 126.9),
    ], tension=0.8)
    c.bstroke([(122.4, 129.4), (127.0, 130.2), (131.4, 129.4), (132.3, 128.2)],
              [0.3, 2.2, 1.9, 0.3], steps=14)

    # --- Forehead rune-stone
    c.polygon([(123, 77.8), (126.4, 81.7), (123, 86.0), (119.6, 81.7)], "#000000")
    c.polygon([(123, 79.8), (124.8, 81.7), (123, 84.0), (121.2, 81.7)], "#ffffff")

    # --- Jaw shadow
    c.bstroke([(120, 142.2), (109, 138.4), (98, 131.5), (88, 123.5)],
              [1.4, 3.8, 3.4, 1.0], steps=24)

    # --- High collar rim behind the neck + inner seam
    c.bstroke([(29, 105.5), (43, 108), (56, 113.5), (67, 121)],
              [1.2, 3.0, 3.2, 1.6], steps=22)
    c.bstroke([(36, 114), (47, 116.5), (58, 121)],
              [0.4, 2.2, 0.5], steps=14)

    # --- Collar and pauldron plate cuts
    c.bstroke([(19, 127.5), (33, 123), (48, 122.5), (60, 127), (72, 135.5)],
              [1.2, 3.4, 3.6, 3.4, 1.8], steps=24)
    c.bstroke([(18, 146.5), (31, 143), (45, 143.5), (57, 149), (70, 158)],
              [2.2, 3.6, 3.6, 3.4, 2.6], steps=22)
    # embossed relief arcs on the collar band
    c.bstroke([(29, 134.8), (37.5, 131), (47, 133.2)], [0.4, 2.4, 0.5], steps=14)
    c.bstroke([(30.5, 140), (39.5, 136.6), (48, 138.6)], [0.3, 1.9, 0.4], steps=14)
    # small front plate rivet and seam
    c.add("M 104.5 142 m -2.2 0 a 2.2 2.2 0 1 0 4.4 0 a 2.2 2.2 0 1 0 -4.4 0", "#000000")
    c.bstroke([(101, 151), (108, 148.5), (115, 150)], [0.4, 2.0, 0.5], steps=12)
    c.bstroke([(98, 145), (106, 152), (114, 160)], [1.0, 3.4, 2.0], steps=16)

    return c


if __name__ == "__main__":
    cv = build()
    name = "RangerHeroHD_v2"
    png = render_canvas(cv, name)
    preview(png, Path(__file__).resolve().parents[1] / "previews" / f"{name}_preview.png")
    print("rendered", png)
