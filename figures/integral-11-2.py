"""Generate the figures of lesson 11.2 (definite integral, Newton-Leibniz, inverse function).

Run from the repo root: python3 figures/integral-11-2.py
It writes figures/integral-11-2-*.svg. Standard library only.

- integral-11-2-riemann.svg: f(x) = 0.35 + 0.6 x - 0.08 x^2 + 0.05 x^3 on [0.5; 4.1], split into
  six equal parts; each rectangle has the height f(xi_k) at a sample point xi_k inside its part.
- integral-11-2-inverse.svg: the increasing f(x) = 0.18 x^2 + 0.25 on [a; b] = [1; 3.6]. The area
  under the graph (blue) and the area to the left of it between f(a) and f(b) (orange) fill the big
  rectangle b x f(b) without the small rectangle a x f(a) (grey).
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
GREY_FILL = "#e5e7eb"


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

    def pts(self, f, a, b, steps=300):
        return [(a + (b - a) * i / steps, f(a + (b - a) * i / steps)) for i in range(steps + 1)]

    def poly(self, points, fill, stroke="none"):
        d = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in points)
        return f'<polygon points="{d}" fill="{fill}" stroke="{stroke}"/>'

    def curve(self, f, a, b, colour, width=3):
        d = "M" + " L".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in self.pts(f, a, b))
        return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def line(self, x1, y1, x2, y2, colour, width=2, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, colour, r=4):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}"/>'

    def axes(self):
        return [
            self.line(self.x0, 0, self.x1, 0, AXIS, 1.5),
            self.line(0, self.y0, 0, self.y1, AXIS, 1.5),
        ]


def riemann():
    w, h = 540, 340
    p = Plot(w, h, 34, (-0.2, 4.5), (-0.4, 5.4))
    f = lambda x: 0.35 + 0.6 * x - 0.08 * x * x + 0.05 * x ** 3
    a, b, n = 0.5, 4.1, 6
    dx = (b - a) / n
    shifts = [0.3, 0.7, 0.5, 0.2, 0.6, 0.45]
    out = head(w, h)
    for k in range(n):
        x0 = a + k * dx
        xi = x0 + shifts[k] * dx
        y = f(xi)
        out.append(p.poly([(x0, 0), (x0 + dx, 0), (x0 + dx, y), (x0, y)], BLUE_FILL, BLUE))
        out.append(p.line(xi, 0, xi, y, GRID, 1, "3 3"))
        out.append(p.dot(xi, y, ORANGE))
    out += p.axes()
    out.append(p.curve(f, 0.3, 4.25, INK, 2.5))
    out.append(text(p.px(a), p.py(0) + 20, "a", 15, INK, style="italic"))
    out.append(text(p.px(b), p.py(0) + 20, "b", 15, INK, style="italic"))
    k = 3
    x0 = a + k * dx
    xi = x0 + shifts[k] * dx
    out.append(text(p.px(xi), p.py(0) + 20, "ξₖ", 15, ORANGE, style="italic"))
    out.append(text(p.px(x0 + dx / 2), p.py(0) + 38, "Δxₖ", 14, BLUE, style="italic"))
    out.append(text(p.px(xi) + 8, p.py(f(xi) / 2), "f(ξₖ)", 14, ORANGE, "start", "italic"))
    out.append(text(p.px(4.2) - 10, p.py(f(4.2)), "y = f(x)", 15, INK, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def inverse():
    w, h = 520, 380
    p = Plot(w, h, 40, (-0.3, 4.4), (-0.3, 3.4))
    f = lambda x: 0.18 * x * x + 0.25
    a, b = 1.0, 3.6
    fa, fb = f(a), f(b)
    out = head(w, h)
    out.append(p.poly([(0, 0), (a, 0), (a, fa), (0, fa)], GREY_FILL))
    under = [(a, 0)] + p.pts(f, a, b) + [(b, 0)]
    out.append(p.poly(under, BLUE_FILL))
    left = [(0, fa)] + p.pts(f, a, b) + [(0, fb)]
    out.append(p.poly(left, ORANGE_FILL))
    out += p.axes()
    out.append(p.line(b, 0, b, fb, GRID, 1.5, "4 4"))
    out.append(p.line(0, fb, b, fb, GRID, 1.5, "4 4"))
    out.append(p.line(a, 0, a, fa, GRID, 1.5, "4 4"))
    out.append(p.line(0, fa, a, fa, GRID, 1.5, "4 4"))
    out.append(p.curve(f, 0.2, 4.1, INK, 2.5))
    out.append(p.dot(a, fa, INK))
    out.append(p.dot(b, fb, INK))
    out.append(text(p.px(a), p.py(0) + 20, "a", 15, INK, style="italic"))
    out.append(text(p.px(b), p.py(0) + 20, "b", 15, INK, style="italic"))
    out.append(text(p.px(0) - 8, p.py(fa) + 5, "f(a)", 14, INK, "end", "italic"))
    out.append(text(p.px(0) - 8, p.py(fb) + 5, "f(b)", 14, INK, "end", "italic"))
    out.append(text(p.px(2.55), p.py(0.45), "∫ f(x) dx", 15, BLUE, style="italic"))
    out.append(text(p.px(1.0), p.py(1.55), "∫ f⁻¹(y) dy", 15, ORANGE, style="italic"))
    out.append(text(p.px(4.1), p.py(f(4.1)) - 8, "y = f(x)", 15, INK, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    assert math.isclose(0.18 * 3.6 ** 2 + 0.25, 2.5828)
    (OUT / "integral-11-2-riemann.svg").write_text(riemann(), encoding="utf-8")
    (OUT / "integral-11-2-inverse.svg").write_text(inverse(), encoding="utf-8")
