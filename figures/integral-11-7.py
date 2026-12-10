"""Generate the figures of lesson 11.7 (Gamma and Beta functions, Fourier series overview).

Run from the repo root: python3 figures/integral-11-7.py
It writes figures/integral-11-7-*.svg. Standard library only.

- integral-11-7-gamma.svg: the graph of Gamma(x) on (0; 5.1] passing through the points
  (n + 1, n!) for n = 0..4, with Gamma(1/2) = sqrt(pi) and Gamma(3/2) = sqrt(pi)/2 marked.
- integral-11-7-meander.svg: the square wave sign(x) on [-pi; pi] and three partial sums of its
  Fourier series (frequencies up to 1, 5 and 25); the overshoot near the jump is visible.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
LIGHT = "#9ca3af"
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

    def axes(self, xticks, yticks, xlabels=None):
        out = []
        for i, t in enumerate(xticks):
            out.append(f'<line x1="{self.px(t):.1f}" y1="{self.py(self.y0):.1f}" x2="{self.px(t):.1f}" '
                       f'y2="{self.py(self.y1):.1f}" stroke="{GRID}" stroke-width="1"/>')
            label = xlabels[i] if xlabels else str(t).replace(".", ",")
            out.append(text(self.px(t), self.py(self.y0) + 18, label, 13, AXIS))
        for t in yticks:
            out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(t):.1f}" x2="{self.px(self.x1):.1f}" '
                       f'y2="{self.py(t):.1f}" stroke="{GRID}" stroke-width="1"/>')
            if t != 0:
                out.append(text(self.px(self.x0) - 8, self.py(t) + 4, str(t).replace(".", ","), 13, AXIS, "end"))
        out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(0):.1f}" x2="{self.px(self.x1):.1f}" '
                   f'y2="{self.py(0):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
        if self.x0 <= 0 <= self.x1:
            out.append(f'<line x1="{self.px(0):.1f}" y1="{self.py(self.y0):.1f}" x2="{self.px(0):.1f}" '
                       f'y2="{self.py(self.y1):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
        return out


def gamma_graph():
    w, h = 520, 380
    p = Plot(w, h, 40, (0, 5.4), (-3, 26))
    out = head(w, h)
    out += p.axes([1, 2, 3, 4, 5], [5, 10, 15, 20, 25])
    # Gamma(x) exceeds the frame near 0, so the curve starts where it re-enters the plot.
    a = 0.04
    while math.gamma(a) > 26:
        a += 0.001
    out.append(f'<path d="{p.path(math.gamma, a, 5.08, 600)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for n in range(5):
        x, y = n + 1, math.factorial(n)
        out.append(f'<circle cx="{p.px(x):.1f}" cy="{p.py(y):.1f}" r="5" fill="{ORANGE}"/>')
    labels = [(1, 1, "0! = 1", 0, 22), (2, 1, "1! = 1", 0, 22), (3, 2, "2! = 2", 0, -12),
              (4, 6, "3! = 6", -10, -8), (5, 24, "4! = 24", -10, 4)]
    for x, y, s, dx, dy in labels:
        anchor = "end" if dx < 0 else "middle"
        out.append(text(p.px(x) + dx, p.py(y) + dy, s, 13, ORANGE, anchor))
    for x, s in ((0.5, "Γ(1/2) = √π"), (1.5, "Γ(3/2) = √π/2")):
        y = math.gamma(x)
        out.append(f'<circle cx="{p.px(x):.1f}" cy="{p.py(y):.1f}" r="5" fill="{GREEN}"/>')
    out.append(text(p.px(0.62), p.py(math.gamma(0.5)) - 14, "Γ(1/2) = √π", 13, GREEN, "start"))
    out.append(text(p.px(1.5), p.py(math.gamma(1.5)) - 12, "Γ(3/2) = √π/2", 13, GREEN, "start"))
    out.append(text(p.px(3.2), p.py(18), "y = Γ(x)", 16, BLUE, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def partial(n_max):
    def f(x):
        return 4 / math.pi * sum(math.sin(k * x) / k for k in range(1, n_max + 1, 2))
    return f


def meander():
    w, h = 580, 320
    pi = math.pi
    p = Plot(w, h, 40, (-pi, pi), (-1.5, 1.5))
    out = head(w, h)
    out += p.axes([-pi, -pi / 2, pi / 2, pi], [-1, 1], ["−π", "−π/2", "π/2", "π"])
    sq = f"M{p.px(-pi):.1f},{p.py(-1):.1f} L{p.px(0):.1f},{p.py(-1):.1f} " \
         f"M{p.px(0):.1f},{p.py(1):.1f} L{p.px(pi):.1f},{p.py(1):.1f}"
    out.append(f'<path d="{sq}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    for n, colour, width in ((1, LIGHT, 2), (5, GREEN, 2), (25, BLUE, 2)):
        out.append(f'<path d="{p.path(partial(n), -pi, pi, 1200)}" fill="none" stroke="{colour}" '
                   f'stroke-width="{width}"/>')
    out.append(text(p.px(-2.95), p.py(1.33), "(4/π) sin x", 13, LIGHT, "start"))
    out.append(text(p.px(-1.2), p.py(1.33), "до sin 5x", 13, GREEN, "start"))
    out.append(text(p.px(0.45), p.py(1.33), "до sin 25x", 13, BLUE, "start"))
    out.append(text(p.px(2.0), p.py(-0.75), "меандр", 14, INK, "middle", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "integral-11-7-gamma.svg").write_text(gamma_graph(), encoding="utf-8")
    (OUT / "integral-11-7-meander.svg").write_text(meander(), encoding="utf-8")
