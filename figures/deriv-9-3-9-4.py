"""Generate the figures of lessons 9.3 (Rolle and Lagrange) and 9.4 (convexity).

Run from the repo root: python3 figures/deriv-9-3-9-4.py
It writes figures/deriv-9-3-*.svg and figures/deriv-9-4-*.svg. Standard library only.

- deriv-9-3-lagrange.svg: f(x) = 2 sqrt(x) on [0.25; 4]. The chord AB has slope 0.8, and the tangent
  at xi = 1.5625 (where f'(xi) = 1/sqrt(xi) = 0.8) is parallel to it.
- deriv-9-4-convex.svg: the convex f(x) = 0.3 x^2 + 0.4. The chord over [0.5; 3.5] lies above the
  graph, the tangent at x = 2 lies below it.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
ORANGE = "#ea580c"
GREEN = "#16a34a"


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
    """Maps math coordinates to the SVG canvas."""

    def __init__(self, w, h, pad, xr, yr):
        self.w, self.h, self.pad = w, h, pad
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr

    def px(self, x):
        return self.pad + (x - self.x0) / (self.x1 - self.x0) * (self.w - 2 * self.pad)

    def py(self, y):
        return self.h - self.pad - (y - self.y0) / (self.y1 - self.y0) * (self.h - 2 * self.pad)

    def path(self, f, a, b, steps=400):
        pts = []
        for i in range(steps + 1):
            x = a + (b - a) * i / steps
            pts.append(f"{self.px(x):.1f},{self.py(f(x)):.1f}")
        return "M" + " L".join(pts)

    def line(self, x1, y1, x2, y2, colour, width=2, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, colour, r=5):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}"/>'

    def axes(self):
        return [
            self.line(self.x0, 0, self.x1, 0, AXIS, 1.5),
            self.line(0, self.y0, 0, self.y1, AXIS, 1.5),
        ]


def lagrange():
    w, h = 520, 340
    p = Plot(w, h, 34, (0, 4.6), (0, 4.6))
    f = lambda x: 2 * math.sqrt(x)
    a, b = 0.25, 4.0
    k = (f(b) - f(a)) / (b - a)
    xi = 1 / k ** 2
    assert abs(1 / math.sqrt(xi) - k) < 1e-12
    out = head(w, h)
    out += p.axes()
    out.append(f'<path d="{p.path(f, 0.02, 4.5)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(p.line(a, f(a), b, f(b), ORANGE, 2, "7 5"))
    tl, tr = 0.1, 3.4
    out.append(p.line(tl, f(xi) + k * (tl - xi), tr, f(xi) + k * (tr - xi), GREEN, 2))
    for x in (a, b):
        out.append(p.line(x, 0, x, f(x), GRID, 1.5, "4 4"))
        out.append(p.dot(x, f(x), ORANGE))
    out.append(p.line(xi, 0, xi, f(xi), GRID, 1.5, "4 4"))
    out.append(p.dot(xi, f(xi), GREEN))
    out.append(text(p.px(a), p.py(0) + 20, "a", 15, INK, style="italic"))
    out.append(text(p.px(b), p.py(0) + 20, "b", 15, INK, style="italic"))
    out.append(text(p.px(xi), p.py(0) + 20, "ξ", 15, GREEN, style="italic"))
    out.append(text(p.px(a) + 14, p.py(f(a)) + 4, "A", 15, ORANGE, "start"))
    out.append(text(p.px(b) - 4, p.py(f(b)) + 22, "B", 15, ORANGE, "end"))
    out.append(text(p.px(2.9), p.py(2.0), "хорда AB", 14, ORANGE))
    out.append(text(p.px(0.75), p.py(2.75), "касательная в ξ", 14, GREEN, "start"))
    out.append(text(p.px(4.45), p.py(f(4.45)) - 10, "y = f(x)", 15, BLUE, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def convex():
    w, h = 520, 340
    p = Plot(w, h, 34, (-0.3, 4.3), (-0.6, 5.6))
    f = lambda x: 0.3 * x * x + 0.4
    a, b, t = 0.5, 3.5, 2.0
    out = head(w, h)
    out += p.axes()
    out.append(f'<path d="{p.path(f, -0.2, 4.1)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(p.line(a, f(a), b, f(b), ORANGE, 2, "7 5"))
    k = 0.6 * t
    out.append(p.line(0.6, f(t) + k * (0.6 - t), 4.1, f(t) + k * (4.1 - t), GREEN, 2))
    for x in (a, b):
        out.append(p.dot(x, f(x), ORANGE))
    out.append(p.dot(t, f(t), GREEN))
    chord = lambda x: f(a) + (f(b) - f(a)) * (x - a) / (b - a)
    out.append(text(p.px(1.5), p.py(chord(1.5)) - 14, "хорда", 15, ORANGE))
    out.append(text(p.px(3.3), p.py(f(t) + k * (3.3 - t)) + 26, "касательная", 15, GREEN, "start"))
    out.append(text(p.px(4.1), p.py(f(4.1)) - 4, "y = f(x)", 15, BLUE, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "deriv-9-3-lagrange.svg").write_text(lagrange(), encoding="utf-8")
    (OUT / "deriv-9-4-convex.svg").write_text(convex(), encoding="utf-8")
