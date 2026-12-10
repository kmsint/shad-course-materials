"""Generate the figures of lessons 15.7 (limit theorems) and 15.8 (statistics).

Run from the repo root: python3 figures/prob-15-7-15-8.py
It writes figures/prob-15-7-*.svg and figures/prob-15-8-*.svg. Standard library only.

- prob-15-7-clt.svg: the number of heads in n tosses of a fair coin, standardised as
  (k - n/2) / (sqrt(n)/2), for n = 4, 16, 64. Each bar has width 1/sigma and height P(k) * sigma,
  so the bars have total area 1 and can be compared with the standard normal density drawn on top.
- prob-15-8-tanks.svg: densities of two unbiased estimates of theta = 100 from n = 4 points of
  U[0; theta]: 2 * mean (an Irwin-Hall density, rescaled) and 5/4 * max (density of the maximum,
  rescaled). Both are centred at theta, the second one is much narrower.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
LIGHT = "#e5e7eb"
BLUE = "#2563eb"
BLUE_FILL = "#bfdbfe"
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

    def bar(self, x0, x1, y, fill, stroke):
        return (f'<rect x="{self.px(x0):.1f}" y="{self.py(y):.1f}" width="{self.px(x1) - self.px(x0):.1f}" '
                f'height="{self.py(0) - self.py(y):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')

    def curve(self, f, a, b, colour, width=2.5, steps=300):
        pts = [(a + (b - a) * i / steps) for i in range(steps + 1)]
        d = "M" + " L".join(f"{self.px(x):.1f},{self.py(f(x)):.1f}" for x in pts)
        return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"/>'

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')


def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def clt():
    w, h = 780, 300
    out = head(w, h)
    for i, n in enumerate((4, 16, 64)):
        p = Plot(20 + i * 255, 46, 230, 200, (-3.6, 3.6), (0, 0.5))
        sigma = math.sqrt(n) / 2
        for k in range(n + 1):
            prob = math.comb(n, k) / 2 ** n
            z = (k - n / 2) / sigma
            half = 0.5 / sigma
            if abs(z) <= 3.6:
                out.append(p.bar(z - half, z + half, prob * sigma, BLUE_FILL, BLUE))
        out.append(p.curve(normal, -3.6, 3.6, ORANGE))
        out.append(p.line(-3.6, 0, 3.6, 0, AXIS))
        for z in (-3, -2, -1, 0, 1, 2, 3):
            out.append(text(p.px(z), p.py(0) + 18, str(z).replace("-", "−"), 12, AXIS))
        out.append(text(p.px(0), 30, f"n = {n}", 16, INK, style="italic"))
    out.append(text(w / 2, h - 6, "столбики — число орлов, сдвинутое и сжатое; кривая — плотность N(0, 1)", 13, AXIS))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def irwin_hall(s, n):
    if s <= 0 or s >= n:
        return 0.0
    total = 0.0
    for k in range(int(s) + 1):
        total += (-1) ** k * math.comb(n, k) * (s - k) ** (n - 1)
    return total / math.factorial(n - 1)


def tanks():
    w, h = 640, 320
    theta, n = 100.0, 4
    # 2 * mean = (theta / 2) * S with S ~ Irwin-Hall(4) on [0; 4].
    f_mean = lambda t: irwin_hall(2 * t / theta, n) * 2 / theta
    # 5/4 * max: max has density 4 m^3 / theta^4 on [0; theta].
    f_max = lambda t: (4 * (0.8 * t) ** 3 / theta ** 4 * 0.8) if 0 < t < 1.25 * theta else 0.0
    p = Plot(50, 30, 560, 230, (0, 200), (0, 0.033))
    out = head(w, h)
    for x in range(0, 201, 25):
        out.append(p.line(x, 0, x, 0.033, LIGHT, 1))
        out.append(text(p.px(x), p.py(0) + 18, str(x), 12, AXIS))
    out.append(p.line(0, 0, 200, 0, AXIS))
    out.append(p.curve(f_mean, 0.5, 199.5, BLUE, 2.5, 400))
    out.append(p.curve(f_max, 0.5, 124.9, ORANGE, 2.5, 400))
    out.append(p.line(125, 0, 125, f_max(124.99), ORANGE, 2.5))
    out.append(p.line(theta, 0, theta, 0.033, INK, 1.5, "6 4"))
    out.append(text(p.px(theta) + 6, p.py(0.031), "θ = 100", 14, INK, "start", "italic"))
    out.append(text(p.px(40), p.py(0.0105), "2 · среднее", 15, BLUE, "middle"))
    out.append(text(p.px(150), p.py(0.027), "5/4 · максимум", 15, ORANGE, "start"))
    out.append(text(w / 2, h - 8, "значение оценки по четырём номерам", 13, AXIS))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "prob-15-7-clt.svg").write_text(clt(), encoding="utf-8")
    (OUT / "prob-15-8-tanks.svg").write_text(tanks(), encoding="utf-8")
