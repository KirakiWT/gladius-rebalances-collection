"""Original Gladius-style unit icon: Aeldari Ranger (hero).

Subject reference: AeldariRangerHero/RangerPreview.jpg (top-right profile).
The outer white silhouette is a cleaned contour traced from that render
(ranger_silhouette.json); every interior black cut, the ear, gorget details,
face features and armour seams are authored by hand below in the ink style of
the shipped Gladius unit icons (160x160, pure white RGB + alpha).

Render:  python ArtistTesting/src/ranger_hero.py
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
    out = []
    for pts in contours:
        out.append("M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z")
    return " ".join(out)


def build() -> Canvas:
    c = Canvas(160)

    # ============================================================ WHITE MASSES
    # 1. Traced outer silhouette of the render (bun, hair, profile, armour).
    c.white(_silhouette_path())

    # 2. Clean lower area: neck / gorget / chest (dark or noisy in the render).
    c.white("""
    M 112 112
    L 128 118
    L 142 124
    L 154 129
    L 160 140
    L 160 160
    L 96 160
    L 94 140
    L 104 124 Z
    """)

    # 3. Long pointed Aeldari ear: dark backing rim + white ear.
    c.black("""
    M 97 67.5
    C 82 64 68 61 52 60
    C 58 68 72 79 93 91
    C 95 92.5 97 94 99 95 Z
    """)
    c.white("""
    M 95 70
    C 82 66.5 68 63.5 56 62.5
    C 62 70 74 80 94 91.5 Z
    """)

    # ============================================================ BLACK CUTS
    # --- Bun: tie band separating the knot from the cap, plus one swirl cut
    c.bstroke([(51, 22.5), (64, 17.5), (80, 12)], [5.2, 4.4, 3.0], steps=24)
    c.bstroke([(49.5, 13), (56.5, 6), (67, 3.6)], [0.6, 2.8, 0.4], steps=18)

    # --- Hair: two deep smooth channels splitting the cap into white bands
    c.bstroke([(83, 21.5), (99, 27.5), (114, 36.5), (128, 46.5), (141, 56.5)],
              [0.5, 3.6, 3.4, 3.0, 0.5], steps=28)
    c.bstroke([(66, 25), (58, 37), (54, 52), (53, 69)],
              [0.5, 3.8, 3.6, 0.6], steps=24)

    # --- Side lock: smooth channels along both edges from crown to sharp tip
    c.bstroke([(86.5, 25), (92, 43), (96.5, 63), (99, 85), (100.5, 107), (101.5, 125), (104.5, 140)],
              [0.5, 3.2, 3.8, 3.8, 3.4, 2.4, 0.4], steps=34)
    c.bstroke([(104.5, 23), (109, 42), (112.5, 62), (114.5, 84), (114.5, 104), (112, 123), (105.5, 140.5)],
              [0.5, 3.4, 4.0, 4.0, 3.6, 2.4, 0.4], steps=34)

    # --- Ear: single cartilage ridge
    c.bstroke([(87, 79.5), (72, 73), (58, 66)], [0.4, 3.2, 0.5], steps=18)

    # --- Brow: heavy wedge rising toward the temple
    c.bstroke([(149.8, 81.6), (141.5, 79.2), (131, 79.8)], [0.4, 3.8, 0.3], steps=20)
    # --- Eye: bold black almond with swept-back tail and short white slit
    eye = [
        (149.6, 87.2),
        (146.4, 84.8),
        (140.5, 84.2),
        (133.8, 84.0),
        (128.0, 83.0),
        (133.0, 86.8),
        (139.5, 88.4),
        (145.8, 88.4),
    ]
    c.bblob(eye, tension=0.8)
    c.wstroke([(137.5, 86.0), (142.5, 86.1), (147.0, 86.8)], [0.8, 2.3, 0.8], steps=14)

    # --- Nostril wing
    c.bstroke([(146.4, 103.4), (150.5, 102.3), (154.2, 101.0)], [0.4, 2.6, 0.4], steps=14)

    # --- Face paint: one bold ranger slash under the eye
    c.bstroke([(135.5, 93.5), (132, 102.5), (126.5, 112)], [0.8, 4.2, 0.4], steps=20)

    # --- Mouth: clean lip line + short lower-lip shadow
    c.bstroke([(140.5, 108.2), (146, 109.6), (151.2, 110.4)], [0.4, 2.8, 0.7], steps=16)
    c.bstroke([(144.2, 115.8), (146.5, 115.4), (148.8, 114.8)], [0.3, 1.6, 0.3], steps=10)

    # --- Forehead rune-stone
    c.polygon([(139, 61.8), (143.2, 68), (139, 74.5), (134.8, 68)], "#000000")
    c.polygon([(139, 64.8), (141.2, 68), (139, 71.6), (136.8, 68)], "#ffffff")

    # --- Jaw shadow / gorget rim under the chin
    c.bstroke([(143.5, 126.8), (132.5, 123.8), (121.5, 117.5), (113.5, 108.5)],
              [1.6, 4.2, 3.8, 1.0], steps=24)

    # --- Gorget front plate seam under the jaw
    c.bstroke([(114, 123), (127, 131.5), (141, 137), (157, 145)],
              [0.8, 3.2, 3.0, 1.0], steps=22)

    # --- Rear gorget wing rim behind the lock
    c.bstroke([(53, 84), (63, 92), (77, 102.5), (89, 113)],
              [0.6, 3.0, 2.8, 0.8], steps=20)

    # --- Left pauldron: rim, radial seams and separation from chest
    c.bstroke([(0, 117), (14, 112), (31, 110), (48, 113)],
              [0.6, 3.0, 3.0, 0.6], steps=20)
    c.bstroke([(24, 113), (31, 130), (36, 159)], [0.5, 3.2, 2.0], steps=18)
    c.bstroke([(48, 113), (56, 131), (63, 159)], [0.8, 3.4, 2.2], steps=18)
    c.bstroke([(72, 133), (80, 146), (89, 159)], [1.2, 3.8, 2.6], steps=16)

    return c


if __name__ == "__main__":
    cv = build()
    name = "RangerHero_v6"
    png = render_canvas(cv, name)
    preview(png, Path(__file__).resolve().parents[1] / "previews" / f"{name}_preview.png")
    print("rendered", png)
