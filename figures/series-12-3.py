"""Generate the figure of lesson 12.3 (summation by parts, Dirichlet test).

Run from the repo root: python3 figures/series-12-3.py
It writes figures/series-12-3-sine-sums.svg. Standard library only.

- series-12-3-sine-sums.svg: two panels.
  Top: partial sums A_n = sin 1 + ... + sin n for n = 1..80. They stay in the band
  [(cos 1/2 - 1) / (2 sin 1/2); (cos 1/2 + 1) / (2 sin 1/2)] ~ [-0.128; 1.958], because
  A_n = (cos 1/2 - cos(n + 1/2)) / (2 sin 1/2).
  Bottom: partial sums of sin 2 / ln 2 + ... + sin n / ln n for n = 2..400. The swings shrink
  like 1 / ln n: the series converges, but slowly.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
ORANGE = "#ea580c"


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

    def polyline(self, points, colour, width=1.5):
        d = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in points)
        return f'<polyline points="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, colour, r=3):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}"/>'


def fmt(v, digits=1):
    return f"{v:.{digits}f}".replace(".", ",").replace("-", "−")


def sine_sums():
    w, h = 640, 560
    out = head(w, h)

    # Top panel: A_n = sin 1 + ... + sin n.
    n_max = 80
    a, sums = 0.0, []
    for n in range(1, n_max + 1):
        a += math.sin(n)
        sums.append((n, a))
    s = math.sin(0.5)
    hi = (math.cos(0.5) + 1) / (2 * s)
    lo = (math.cos(0.5) - 1) / (2 * s)
    # The closed form must match the direct sums, or the band is drawn wrong.
    assert all(abs(v - (math.cos(0.5) - math.cos(n + 0.5)) / (2 * s)) < 1e-9 for n, v in sums)
    top = Plot(60, 40, 540, 200, (0, n_max + 1), (-0.6, 2.4))
    for y in (-0.5, 0, 0.5, 1, 1.5, 2):
        out.append(top.line(0, y, n_max + 1, y, GRID, 1))
        out.append(text(top.px(0) - 8, top.py(y) + 5, fmt(y), 12, AXIS, "end"))
    out.append(top.line(0, hi, n_max + 1, hi, ORANGE, 2, "6 4"))
    out.append(top.line(0, lo, n_max + 1, lo, ORANGE, 2, "6 4"))
    out.append(text(top.px(n_max + 1), top.py(hi) - 8, "≈ 1,958", 13, ORANGE, "end"))
    out.append(text(top.px(n_max + 1), top.py(lo) + 18, "≈ −0,128", 13, ORANGE, "end"))
    out.append(top.polyline(sums, "#9ca3af", 1.2))
    for n, v in sums:
        out.append(top.dot(n, v, BLUE))
    for n in (1, 20, 40, 60, 80):
        out.append(text(top.px(n), top.py(-0.6) + 18, str(n), 12, AXIS))
    out.append(text(w / 2, 24, "Aₙ = sin 1 + sin 2 + … + sin n: колеблется, но не уходит из полосы", 15, INK))

    # Bottom panel: partial sums of sin k / ln k from k = 2.
    m_max = 400
    t, tails = 0.0, []
    for k in range(2, m_max + 1):
        t += math.sin(k) / math.log(k)
        tails.append((k, t))
    bot = Plot(60, 330, 540, 190, (0, m_max + 4), (0, 1.6))
    for y in (0, 0.5, 1, 1.5):
        out.append(bot.line(0, y, m_max + 4, y, GRID, 1))
        out.append(text(bot.px(0) - 8, bot.py(y) + 5, fmt(y), 12, AXIS, "end"))
    out.append(bot.polyline(tails, BLUE, 1.6))
    for n in (2, 100, 200, 300, 400):
        out.append(text(bot.px(n), bot.py(0) + 18, str(n), 12, AXIS))
    out.append(text(w / 2, 314, "sin 2 / ln 2 + … + sin n / ln n: размах колебаний медленно тает", 15, INK))
    out.append(text(w / 2, h - 6, "n", 14, AXIS, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "series-12-3-sine-sums.svg").write_text(sine_sums(), encoding="utf-8")
