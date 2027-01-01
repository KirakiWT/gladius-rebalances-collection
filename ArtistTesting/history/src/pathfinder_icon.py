"""Original Gladius-style unit icon: Aeldari Pathfinder (helmeted scout).

An independent design in the language of the shipped Eldar helmet icons
(Dark Reaper / Autarch / Fire Dragon): tall vented crest, rounded dome,
vertical black sensor visor with a bright dot, circular side joint, angular
jaw guard with grille, and wrapped cloak folds.  Hand-authored vector ink.

Render:  python ArtistTesting/src/pathfinder_icon.py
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
    # Cloak / cowl mass filling the lower frame.
    c.white("""
    M 0 160
    L 0 145
    L 14 135
    L 38 124
    L 62 130
    L 90 138
    L 122 137
    L 146 144
    L 160 150
    L 160 160 Z
    """)

    # Helmet silhouette: tall crest + rounded dome + angular jaw guard.
    c.white("""
    M 46 4
    C 56 2 66 4 74 9
    C 77 18 80 27 86 34
    C 102 30 118 37 128 49
    C 135 57 138 68 138 80
    L 136 92
    L 140 102
    L 136 114
    L 126 124
    L 112 131
    C 98 136 82 136 68 132
    C 52 127 40 116 34 102
    C 29 90 29 76 34 62
    C 39 51 47 43 56 38
    C 51 27 47 16 46 4 Z
    """)

    # ============================================================ BLACK CUTS
    # --- Crest separation and vent holes
    c.bstroke([(52, 38.5), (68, 40), (84, 36)], [3.2, 3.8, 2.6], steps=16)
    c.add("M 57 12 m -2.5 0 a 2.5 2.5 0 1 0 5 0 a 2.5 2.5 0 1 0 -5 0", "#000000")
    c.add("M 61 20.5 m -2.6 0 a 2.6 2.6 0 1 0 5.2 0 a 2.6 2.6 0 1 0 -5.2 0", "#000000")
    c.add("M 65.5 29 m -2.6 0 a 2.6 2.6 0 1 0 5.2 0 a 2.6 2.6 0 1 0 -5.2 0", "#000000")

    # --- Panel seam between dome and side plate
    c.bstroke([(88, 36), (82, 50), (79, 66)], [1.0, 3.2, 0.8], steps=16)

    # --- Brow ridge cut above the sensor visor
    c.bstroke([(84, 43), (108, 43.5), (132, 51.5)], [0.8, 3.8, 1.6], steps=20)

    # --- Vertical sensor visor: rounded black slot + white lens dot
    c.bblob([
        (112.5, 49.5),
        (118.5, 49),
        (123.5, 53),
        (123.5, 60),
        (121.5, 92),
        (119, 97),
        (113.5, 98),
        (108, 95.5),
        (106, 90),
        (108.5, 58),
        (109.5, 53),
    ], tension=0.9)
    c.add("M 115.2 65 m -2.7 0 a 2.7 2.7 0 1 0 5.4 0 a 2.7 2.7 0 1 0 -5.4 0", "#ffffff")

    # --- Circular side joint (ring + hub)
    c.add("M 52 84 m -12.2 0 a 12.2 12.2 0 1 0 24.4 0 a 12.2 12.2 0 1 0 -24.4 0", "#000000")
    c.add("M 52 84 m -7.6 0 a 7.6 7.6 0 1 0 15.2 0 a 7.6 7.6 0 1 0 -15.2 0", "#ffffff")
    c.add("M 52 84 m -3.2 0 a 3.2 3.2 0 1 0 6.4 0 a 3.2 3.2 0 1 0 -6.4 0", "#000000")

    # --- Angular cheek / jaw guard seam
    c.bstroke([(63, 97), (82, 108), (104, 116), (124, 119), (134, 112)],
              [1.2, 3.8, 3.6, 3.0, 1.8], steps=24)

    # --- Jaw plate grille (three slanted slits)
    c.bstroke([(106, 120.5), (112, 121.5), (118, 122)], [0.6, 2.6, 0.6], steps=10)
    c.bstroke([(104, 125), (109.5, 126), (115, 126.5)], [0.6, 2.4, 0.6], steps=10)

    # --- Small rank mark on the cheek plate
    c.bstroke([(124, 101), (129.5, 103), (135, 105.5)], [0.5, 2.4, 0.7], steps=8)

    # --- Dark gap under the jaw separating helmet from cloak
    c.bstroke([(58, 127.5), (76, 133), (96, 135), (113, 132), (124, 124)],
              [1.4, 3.8, 3.6, 3.0, 1.8], steps=24)

    # --- Cloak folds wrapping the shoulders
    c.bstroke([(2, 150), (22, 140), (44, 138), (68, 146), (84, 160)],
              [1.4, 3.6, 3.4, 3.0, 2.2], steps=24)
    c.bstroke([(54, 141), (74, 142), (94, 149), (108, 160)],
              [0.8, 3.2, 3.0, 2.0], steps=18)
    c.bstroke([(118, 142), (136, 147), (157, 155)],
              [1.2, 3.2, 1.6], steps=16)

    return c


if __name__ == "__main__":
    cv = build()
    name = "Pathfinder_v5"
    png = render_canvas(cv, name)
    preview(png, Path(__file__).resolve().parents[1] / "previews" / f"{name}_preview.png")
    print("rendered", png)
