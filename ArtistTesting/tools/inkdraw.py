"""Tiny vector ink toolkit for Gladius-style 160x160 white pictogram icons.

Authoring model: SVG rendered white-on-black by librsvg (ImageMagick), then
the luminance is used as the alpha channel of a pure-white RGBA image.
Nothing here is generative: every shape is explicit geometry written by hand
in the icon scripts.
"""
from __future__ import annotations

import math
from typing import Iterable, Sequence

Point = tuple[float, float]


def _fmt(v: float) -> str:
    return f"{v:.3f}".rstrip("0").rstrip(".")


def catmull_path(points: Sequence[Point], closed: bool = True, tension: float = 1.0) -> str:
    """Smooth cubic Bezier path through control points (Catmull-Rom)."""
    pts = list(points)
    n = len(pts)
    if n < 2:
        return ""
    d = [f"M {_fmt(pts[0][0])} {_fmt(pts[0][1])}"]
    segs = n if closed else n - 1
    for i in range(segs):
        p0 = pts[(i - 1) % n] if closed else pts[max(i - 1, 0)]
        p1 = pts[i % n]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed else pts[min(i + 2, n - 1)]
        t = tension / 6.0
        c1 = (p1[0] + (p2[0] - p0[0]) * t, p1[1] + (p2[1] - p0[1]) * t)
        c2 = (p2[0] - (p3[0] - p1[0]) * t, p2[1] - (p3[1] - p1[1]) * t)
        d.append(
            f"C {_fmt(c1[0])} {_fmt(c1[1])} {_fmt(c2[0])} {_fmt(c2[1])} {_fmt(p2[0])} {_fmt(p2[1])}"
        )
    if closed:
        d.append("Z")
    return " ".join(d)


def _sample_catmull(points: Sequence[Point], steps: int = 18) -> list[Point]:
    pts = list(points)
    n = len(pts)
    out: list[Point] = []
    for i in range(n - 1):
        p0 = pts[max(i - 1, 0)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        for s in range(steps):
            t = s / steps
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def stroke_path(points: Sequence[Point], widths: Sequence[float], steps: int = 18) -> str:
    """Variable-width ink stroke around a smooth centre line.

    points: centre-line control points
    widths: full stroke width at each control point (same length as points)
    """
    assert len(points) == len(widths) and len(points) >= 2
    center = _sample_catmull(points, steps=steps)
    # interpolate width along the same parameterisation
    w_samples: list[float] = []
    for i in range(len(points) - 1):
        w0, w1 = widths[i], widths[i + 1]
        for s in range(steps):
            t = s / steps
            # smoothstep keeps ends from kinking
            u = t * t * (3 - 2 * t)
            w_samples.append(w0 + (w1 - w0) * u)
    w_samples.append(widths[-1])

    left: list[Point] = []
    right: list[Point] = []
    n = len(center)
    for i, (x, y) in enumerate(center):
        if i == 0:
            dx, dy = center[1][0] - x, center[1][1] - y
        elif i == n - 1:
            dx, dy = x - center[i - 1][0], y - center[i - 1][1]
        else:
            dx, dy = center[i + 1][0] - center[i - 1][0], center[i + 1][1] - center[i - 1][1]
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / ln, dx / ln
        hw = w_samples[i] * 0.5
        left.append((x + nx * hw, y + ny * hw))
        right.append((x - nx * hw, y - ny * hw))
    poly = left + right[::-1]
    d = [f"M {_fmt(poly[0][0])} {_fmt(poly[0][1])}"]
    for x, y in poly[1:]:
        d.append(f"L {_fmt(x)} {_fmt(y)}")
    d.append("Z")
    return " ".join(d)


class Canvas:
    def __init__(self, size: int = 160, background: str = "#000000"):
        self.size = size
        self.background = background
        self.items: list[str] = []

    def add(self, d: str, fill: str = "#ffffff") -> None:
        if d:
            self.items.append(f'<path d="{d}" fill="{fill}"/>')

    def white(self, d: str) -> None:
        self.add(d, "#ffffff")

    def black(self, d: str) -> None:
        self.add(d, "#000000")

    def blob(self, points: Sequence[Point], fill: str = "#ffffff", tension: float = 1.0) -> None:
        self.add(catmull_path(points, closed=True, tension=tension), fill)

    def wblob(self, points: Sequence[Point], tension: float = 1.0) -> None:
        self.blob(points, "#ffffff", tension)

    def bblob(self, points: Sequence[Point], tension: float = 1.0) -> None:
        self.blob(points, "#000000", tension)

    def ink(self, points: Sequence[Point], widths: Sequence[float], fill: str = "#000000", steps: int = 18) -> None:
        self.add(stroke_path(points, widths, steps=steps), fill)

    def bstroke(self, points: Sequence[Point], widths: Sequence[float], steps: int = 18) -> None:
        self.ink(points, widths, "#000000", steps)

    def wstroke(self, points: Sequence[Point], widths: Sequence[float], steps: int = 18) -> None:
        self.ink(points, widths, "#ffffff", steps)

    def polygon(self, points: Sequence[Point], fill: str = "#ffffff") -> None:
        d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in points) + " Z"
        self.add(d, fill)

    def svg(self, render_px: int = 640) -> str:
        s = self.size
        body = "\n".join(self.items)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s} {s}" '
            f'width="{render_px}" height="{render_px}">\n'
            f'<rect width="{s}" height="{s}" fill="{self.background}"/>\n'
            f"{body}\n</svg>\n"
        )
