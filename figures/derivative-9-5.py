"""Generate the figure of lesson 9.5 (Taylor polynomials).

Run from the repo root: python3 figures/derivative-9-5.py
It writes figures/derivative-9-5-sin-polys.svg. Standard library only.

- derivative-9-5-sin-polys.svg: sin x on [-7, 7] with its Taylor polynomials at 0 of degrees
  1, 3, 5 and 7. Each next polynomial hugs the sine on a wider stretch around 0; far from 0
  every polynomial runs away. Curves are clipped to the plot box.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
# Degrees 1, 3, 5, 7: light to dark, so the order reads without a legend lookup.
POLY_COLOURS = ["#fdba74", "#fb923c", "#ea580c", "#9a3412"]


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

    def path(self, f, a, b, steps=600):
        pts = []
        for i in range(steps + 1):
            x = a + (b - a) * i / steps
            # Clamp far outside the box: the clip path cuts the rest, huge numbers only bloat the file.
            y = max(self.y0 - 5, min(self.y1 + 5, f(x)))
            pts.append(f"{self.px(x):.1f},{self.py(y):.1f}")
        return "M" + " L".join(pts)


def taylor_sin(n):
    def t(x):
        return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range((n - 1) // 2 + 1))
    return t


def sin_polys():
    w, h = 620, 340
    p = Plot(w, h, 34, (-7, 7), (-2.4, 2.4))
    out = head(w, h + 34)
    out.append(f'<clipPath id="box"><rect x="{p.px(-7):.1f}" y="{p.py(2.4):.1f}" '
               f'width="{p.px(7) - p.px(-7):.1f}" height="{p.py(-2.4) - p.py(2.4):.1f}"/></clipPath>')
    for t in range(-6, 7, 2):
        if t:
            out.append(f'<line x1="{p.px(t):.1f}" y1="{p.py(-2.4):.1f}" x2="{p.px(t):.1f}" y2="{p.py(2.4):.1f}" '
                       f'stroke="{GRID}" stroke-width="1"/>')
            out.append(text(p.px(t), p.py(0) + 18, str(t).replace("-", "−"), 13, AXIS))
    for t in (-2, -1, 1, 2):
        out.append(f'<line x1="{p.px(-7):.1f}" y1="{p.py(t):.1f}" x2="{p.px(7):.1f}" y2="{p.py(t):.1f}" '
                   f'stroke="{GRID}" stroke-width="1"/>')
        out.append(text(p.px(0) - 8, p.py(t) + 4, str(t).replace("-", "−"), 13, AXIS, "end"))
    out.append(f'<line x1="{p.px(-7):.1f}" y1="{p.py(0):.1f}" x2="{p.px(7):.1f}" y2="{p.py(0):.1f}" '
               f'stroke="{AXIS}" stroke-width="1.5"/>')
    out.append(f'<line x1="{p.px(0):.1f}" y1="{p.py(-2.4):.1f}" x2="{p.px(0):.1f}" y2="{p.py(2.4):.1f}" '
               f'stroke="{AXIS}" stroke-width="1.5"/>')
    for n, colour in zip((1, 3, 5, 7), POLY_COLOURS):
        out.append(f'<path d="{p.path(taylor_sin(n), -7, 7)}" fill="none" stroke="{colour}" '
                   f'stroke-width="2" clip-path="url(#box)"/>')
    out.append(f'<path d="{p.path(math.sin, -7, 7)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    # Legend in one row under the plot, so it covers no curve.
    items = [("sin x", BLUE, 3, "italic")] + [(f"степень {n}", c, 2, "normal") for n, c in zip((1, 3, 5, 7), POLY_COLOURS)]
    x = 40
    for label, colour, width, style in items:
        out.append(f'<line x1="{x}" y1="{h + 16}" x2="{x + 24}" y2="{h + 16}" stroke="{colour}" stroke-width="{width}"/>')
        out.append(text(x + 30, h + 21, label, 14, INK, "start", style))
        x += 116
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "derivative-9-5-sin-polys.svg").write_text(sin_polys(), encoding="utf-8")
