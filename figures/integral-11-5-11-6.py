"""Generate the figures of lessons 11.5 (improper integrals) and 11.6 (integrals with a parameter).

Run from the repo root: python3 figures/integral-11-5-11-6.py
It writes figures/integral-11-5-*.svg and figures/integral-11-6-*.svg. Standard library only.

- integral-11-5-tails.svg: 1/x and 1/x^2 on [1, 8] with the area under each shaded. The area under
  1/x^2 to the right of 1 is 1, the area under 1/x is infinite, although both graphs go to zero.
- integral-11-6-peaks.svg: (1 + x^2)^(-n) on [-3, 3] for n = 1, 4, 16, 64. The peak at zero keeps
  height 1 and narrows like 1/sqrt(n): this is where the mass of the integral sits (Laplace's method).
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
PURPLE = "#7c3aed"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{colour}">{s}</text>'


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

    def points(self, f, a, b, steps=400):
        return [(self.px(a + (b - a) * i / steps), self.py(f(a + (b - a) * i / steps))) for i in range(steps + 1)]

    def curve(self, f, a, b, colour, width=2.5):
        pts = " L".join(f"{x:.1f},{y:.1f}" for x, y in self.points(f, a, b))
        return f'<path d="M{pts}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def area(self, f, a, b, colour, opacity):
        pts = self.points(f, a, b)
        d = f"M{self.px(a):.1f},{self.py(0):.1f} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts)
        d += f" L{self.px(b):.1f},{self.py(0):.1f} Z"
        return f'<path d="{d}" fill="{colour}" fill-opacity="{opacity}" stroke="none"/>'

    def axes(self, xticks, yticks):
        out = []
        for t in xticks:
            out.append(f'<line x1="{self.px(t):.1f}" y1="{self.py(self.y0):.1f}" x2="{self.px(t):.1f}" '
                       f'y2="{self.py(self.y1):.1f}" stroke="{GRID}"/>')
            out.append(text(self.px(t), self.py(self.y0) + 20, f"{t:g}".replace("-", "−"), 13, AXIS))
        for t in yticks:
            out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(t):.1f}" x2="{self.px(self.x1):.1f}" '
                       f'y2="{self.py(t):.1f}" stroke="{GRID}"/>')
            out.append(text(self.px(self.x0) - 8, self.py(t) + 4, f"{t:g}", 13, AXIS, "end"))
        out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(0):.1f}" x2="{self.px(self.x1):.1f}" '
                   f'y2="{self.py(0):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
        return out


def legend(x, y, items):
    """Colour swatches with labels, one per line, starting at (x, y)."""
    out = []
    for i, (colour, label) in enumerate(items):
        yy = y + 24 * i
        out.append(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + 26:.1f}" y2="{yy:.1f}" stroke="{colour}" stroke-width="3"/>')
        out.append(text(x + 34, yy + 5, label, 15, colour, "start"))
    return out


def tails():
    p = Plot(640, 340, 50, (0, 8.4), (0, 1.15))
    out = head(640, 340)
    out += p.axes([1, 2, 3, 4, 5, 6, 7, 8], [0.5, 1])
    out.append(p.area(lambda x: 1 / x, 1, 8.4, ORANGE, 0.18))
    out.append(p.area(lambda x: 1 / x ** 2, 1, 8.4, BLUE, 0.35))
    out.append(p.curve(lambda x: 1 / x, 0.87, 8.4, ORANGE))
    out.append(p.curve(lambda x: 1 / x ** 2, 0.93, 8.4, BLUE))
    out += legend(p.px(3.6), p.py(1.0), [(ORANGE, "y = 1/x: площадь бесконечна"), (BLUE, "y = 1/x²: площадь 1")])
    out.append("</svg>")
    return "\n".join(out) + "\n"


def peaks():
    p = Plot(640, 340, 50, (-3, 3), (0, 1.1))
    out = head(640, 340)
    out += p.axes([-3, -2, -1, 0, 1, 2, 3], [0.5, 1])
    for n, colour in ((1, ORANGE), (4, GREEN), (16, BLUE), (64, PURPLE)):
        out.append(p.curve(lambda x, n=n: (1 + x * x) ** -n, -3, 3, colour))
    out += legend(p.px(1.5), p.py(1.0), [(ORANGE, "n = 1"), (GREEN, "n = 4"), (BLUE, "n = 16"), (PURPLE, "n = 64")])
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "integral-11-5-tails.svg").write_text(tails(), encoding="utf-8")
    (OUT / "integral-11-6-peaks.svg").write_text(peaks(), encoding="utf-8")
