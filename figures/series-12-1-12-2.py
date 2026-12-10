"""Generate the figures of lessons 12.1 (comparison with a benchmark) and 12.2 (Leibniz test).

Run from the repo root: python3 figures/series-12-1-12-2.py
It writes figures/series-12-*.svg. Standard library only.

- series-12-1-stairs.svg: the integral test for f(x) = 1/x^1.3 on [1; 8]. Left panel: rectangles
  [n; n+1] x f(n) lie above the graph, so f(1) + ... + f(N) >= integral from 1 to N+1. Right panel:
  rectangles [n-1; n] x f(n) lie under the graph, so f(2) + ... + f(N) <= integral from 1 to N.
- series-12-2-swing.svg: partial sums S_n of 1 - 1/2 + 1/3 - ... for n = 1..14, joined by a zigzag,
  with the horizontal line y = ln 2. Odd sums are above ln 2, even sums are below, and the swing
  shrinks: |S - S_n| <= 1/(n+1).
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#9ca3af"
BLUE = "#2563eb"
BLUE_FILL = "#bfdbfe"
ORANGE = "#ea580c"
ORANGE_FILL = "#fed7aa"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


class Plot:
    """Maps math coordinates to a rectangle of the SVG canvas."""

    def __init__(self, left, top, w, h, xr, yr):
        self.left, self.top, self.w, self.h = left, top, w, h
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr

    def px(self, x):
        return self.left + (x - self.x0) / (self.x1 - self.x0) * self.w

    def py(self, y):
        return self.top + self.h - (y - self.y0) / (self.y1 - self.y0) * self.h

    def rect(self, x0, x1, y, fill, stroke):
        return (f'<rect x="{self.px(x0):.1f}" y="{self.py(y):.1f}" width="{self.px(x1) - self.px(x0):.1f}" '
                f'height="{self.py(0) - self.py(y):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')

    def curve(self, f, a, b, colour, width=2.5, steps=300):
        pts = [(a + (b - a) * i / steps) for i in range(steps + 1)]
        d = "M" + " L".join(f"{self.px(x):.1f},{self.py(f(x)):.1f}" for x in pts)
        return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def polyline(self, points, colour, width=1.5):
        d = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in points)
        return f'<polyline points="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, colour, r=4):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}"/>'


def stairs():
    w, h = 720, 320
    f = lambda x: x ** -1.3
    out = head(w, h)
    panels = [
        (Plot(40, 40, 290, 230, (0.6, 8.4), (0, 1.1)), "above"),
        (Plot(400, 40, 290, 230, (0.6, 8.4), (0, 1.1)), "below"),
    ]
    for p, kind in panels:
        for n in range(1, 8):
            if kind == "above":
                out.append(p.rect(n, n + 1, f(n), ORANGE_FILL, ORANGE))
            else:
                out.append(p.rect(n, n + 1, f(n + 1), BLUE_FILL, BLUE))
        out.append(p.line(0.6, 0, 8.4, 0, AXIS))
        out.append(p.line(1, 0, 1, 1.1, AXIS, 1, "4 3"))
        out.append(p.curve(f, 0.9, 8.3, INK))
        for n in range(1, 9):
            out.append(text(p.px(n), p.py(0) + 18, str(n), 13, AXIS))
        out.append(text(p.px(5.6), p.py(0.62), "y = f(x)", 15, INK, style="italic"))
    a, b = panels[0][0], panels[1][0]
    out.append(text(a.px(4.5), 24, "f(1) + … + f(7) ≥ ∫₁⁸ f", 15, ORANGE))
    out.append(text(b.px(4.5), 24, "f(2) + … + f(8) ≤ ∫₁⁸ f", 15, BLUE))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def swing():
    w, h = 620, 330
    n_max = 14
    s, sums = 0.0, []
    for n in range(1, n_max + 1):
        s += (-1) ** (n + 1) / n
        sums.append((n, s))
    p = Plot(56, 30, 530, 250, (0.4, n_max + 0.6), (0.45, 1.05))
    out = head(w, h)
    for y in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        out.append(p.line(0.4, y, n_max + 0.6, y, "#e5e7eb", 1))
        out.append(text(p.px(0.4) - 8, p.py(y) + 5, f"{y:.1f}".replace(".", ","), 12, AXIS, "end"))
    out.append(p.line(0.4, math.log(2), n_max + 0.6, math.log(2), ORANGE, 2, "6 4"))
    out.append(text(p.px(n_max + 0.5), p.py(math.log(2)) - 8, "ln 2", 15, ORANGE, "end", "italic"))
    out.append(p.polyline(sums, GRID, 1.5))
    for n, v in sums:
        out.append(p.dot(n, v, BLUE if n % 2 else INK))
        out.append(text(p.px(n), p.py(0.45) + 18, str(n), 12, AXIS))
    out.append(text(p.px(n_max / 2 + 0.5), h - 4, "n", 14, AXIS, style="italic"))
    out.append(text(p.px(1) + 10, p.py(1.0) + 5, "S₁ = 1", 14, BLUE, "start", "italic"))
    out.append(text(p.px(2) + 10, p.py(0.5) + 5, "S₂ = 1/2", 14, INK, "start", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "series-12-1-stairs.svg").write_text(stairs(), encoding="utf-8")
    (OUT / "series-12-2-swing.svg").write_text(swing(), encoding="utf-8")
