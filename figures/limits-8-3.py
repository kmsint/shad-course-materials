"""Generate the figures of lesson 8.3 (equivalents, remarkable limits, dominant term).

Run from the repo root: python3 figures/limits-8-3.py
It writes figures/limits-8-3-*.svg. Standard library only.

- limits-8-3-sinc.svg: the graph of sin(x)/x on [-12, 12] with a hollow point at x = 0, where the
  function is not defined but its values approach 1.
- limits-8-3-max-graph.svg: the answer of ШАД 2015-exam-3#1, f(x) = max(1, x, x^2/2) on [0, 3.2],
  drawn over the three candidate curves; the kinks at x = 1 and x = 2 are marked.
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

    def axes(self, xticks, yticks, ylabel_x=0):
        out = []
        for t in xticks:
            out.append(f'<line x1="{self.px(t):.1f}" y1="{self.py(self.y0):.1f}" x2="{self.px(t):.1f}" '
                       f'y2="{self.py(self.y1):.1f}" stroke="{GRID}" stroke-width="1"/>')
            out.append(text(self.px(t), self.py(0) + 18, str(t).replace(".", ","), 13, AXIS))
        for t in yticks:
            out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(t):.1f}" x2="{self.px(self.x1):.1f}" '
                       f'y2="{self.py(t):.1f}" stroke="{GRID}" stroke-width="1"/>')
            if t != 0:
                out.append(text(self.px(ylabel_x) - 8, self.py(t) + 4, str(t).replace(".", ","), 13, AXIS, "end"))
        out.append(f'<line x1="{self.px(self.x0):.1f}" y1="{self.py(0):.1f}" x2="{self.px(self.x1):.1f}" '
                   f'y2="{self.py(0):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
        out.append(f'<line x1="{self.px(0):.1f}" y1="{self.py(self.y0):.1f}" x2="{self.px(0):.1f}" '
                   f'y2="{self.py(self.y1):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
        return out


def sinc():
    w, h = 560, 260
    p = Plot(w, h, 40, (-12, 12), (-0.4, 1.2))
    out = head(w, h)
    out += p.axes([-12, -9, -6, -3, 3, 6, 9, 12], [-0.2, 0.2, 0.4, 0.6, 0.8, 1], ylabel_x=-12)
    out.append(f'<line x1="{p.px(-12):.1f}" y1="{p.py(1):.1f}" x2="{p.px(12):.1f}" y2="{p.py(1):.1f}" '
               f'stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    f = lambda x: math.sin(x) / x
    out.append(f'<path d="{p.path(f, -12, -0.05)}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    out.append(f'<path d="{p.path(f, 0.05, 12)}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    out.append(f'<circle cx="{p.px(0):.1f}" cy="{p.py(1):.1f}" r="5" fill="#ffffff" stroke="{BLUE}" stroke-width="2"/>')
    out.append(text(p.px(5.2), p.py(0.62), "y = sin x / x", 15, BLUE, style="italic"))
    out.append(text(p.px(-7.5), p.py(1) - 8, "y = 1", 14, ORANGE, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def max_graph():
    w, h = 460, 380
    p = Plot(w, h, 36, (0, 3.2), (0, 5.2))
    out = head(w, h)
    out += p.axes([0.5, 1, 1.5, 2, 2.5, 3], [1, 2, 3, 4, 5])
    dash = 'stroke-dasharray="6 4"'
    out.append(f'<path d="{p.path(lambda x: 1, 0, 3.2, 2)}" fill="none" stroke="{LIGHT}" stroke-width="1.5" {dash}/>')
    out.append(f'<path d="{p.path(lambda x: x, 0, 3.2, 2)}" fill="none" stroke="{LIGHT}" stroke-width="1.5" {dash}/>')
    out.append(f'<path d="{p.path(lambda x: x * x / 2, 0, 3.2)}" fill="none" stroke="{LIGHT}" stroke-width="1.5" {dash}/>')
    out.append(f'<path d="{p.path(lambda x: max(1, x, x * x / 2), 0, 3.2, 640)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for x in (1, 2):
        y = max(1, x, x * x / 2)
        out.append(f'<circle cx="{p.px(x):.1f}" cy="{p.py(y):.1f}" r="5" fill="{ORANGE}"/>')
    out.append(text(p.px(3.05), p.py(1) - 8, "y = 1", 13, AXIS, "end", "italic"))
    out.append(text(p.px(3.1), p.py(3.1) + 22, "y = x", 13, AXIS, "end", "italic"))
    out.append(text(p.px(2.35), p.py(4.4), "y = x²/2", 13, AXIS, "end", "italic"))
    out.append(text(p.px(0.55), p.py(1) - 12, "y = f(x)", 15, BLUE, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "limits-8-3-sinc.svg").write_text(sinc(), encoding="utf-8")
    (OUT / "limits-8-3-max-graph.svg").write_text(max_graph(), encoding="utf-8")
