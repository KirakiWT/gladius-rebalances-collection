"""Original Gladius-style upgrade emblem: Aeldari Pathfinder Eye-rune.

A clean symbolic glyph in the style of the shipped Eldar upgrade icons
(bold white emblem on alpha + transparent negative-space cuts): a split
spear-point rune and a tail fang on a ring, enclosing a sharp pathfinder eye.

Render:  python ArtistTesting/src/upgrade_emblem.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
from inkdraw import Canvas  # noqa: E402
from render import render_canvas, preview  # noqa: E402


def circle_d(cx: float, cy: float, r: float) -> str:
    return (
        f"M {cx - r} {cy} "
        f"a {r} {r} 0 1 0 {2 * r} 0 "
        f"a {r} {r} 0 1 0 {-2 * r} 0 Z"
    )


def build() -> Canvas:
    c = Canvas(160)

    # --- Outer ring
    c.white(circle_d(80, 86, 48))
    c.black(circle_d(80, 86, 36))

    # --- Tail fang fused to the ring, separated by an incised arc
    c.white("""
    M 66 128
    L 94 128
    L 80 158 Z
    """)
    c.bstroke([(66, 131.5), (80, 136), (94, 131.5)], [0.8, 3.8, 0.8], steps=18)

    # --- Split spear-point rune rising above the ring
    c.white("""
    M 80 2
    C 87 14 93 27 97 40
    L 88 44
    L 80 40
    L 72 44
    L 63 40
    C 67 27 73 14 80 2 Z
    """)
    c.bstroke([(60, 47), (80, 42), (100, 47)], [0.8, 4.2, 0.8], steps=20)
    c.bstroke([(80, 10), (80, 25), (80, 38)], [0.6, 3.2, 1.6], steps=10)

    # --- Pathfinder eye inside the ring
    c.white("""
    M 48 86
    C 59 73 70 68 80 68
    C 90 68 101 73 112 86
    C 101 99 90 104 80 104
    C 70 104 59 99 48 86 Z
    """)
    # iris: transparent disc, bright pupil ring and dark centre
    c.black(circle_d(80, 86, 13.5))
    c.white(circle_d(80, 86, 6.2))
    c.black(circle_d(80, 86, 2.6))

    return c


if __name__ == "__main__":
    cv = build()
    name = "PathfinderEyeRune"
    png = render_canvas(cv, name)
    preview(png, Path(__file__).resolve().parents[1] / "previews" / f"{name}_preview.png")
    print("rendered", png)
