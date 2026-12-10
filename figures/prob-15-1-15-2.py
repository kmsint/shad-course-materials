"""Generate the figures of lessons 15.1 (distribution function and density) and 15.2 (geometric probability).

Run from the repo root: python3 figures/prob-15-1-15-2.py
It writes figures/prob-15-*.svg. Standard library only.

- prob-15-1-histogram.svg: X ~ Exp(1). Bars over bins of width 0.5 (left) and 0.1 (right) have height
  P(X in bin) / width, so their area is the probability of the bin. The curve is the density e^{-x}:
  the narrower the bins, the closer the bars hug it.
- prob-15-1-tails.svg: the tail P(X > t) = e^{-t} of X ~ Exp(1) with the area under it shaded. The
  area equals E X (the continuous tail formula), here 1.
- prob-15-2-meeting.svg: the ShAD 2019 meeting problem. Arrival minutes after 8:00 of Lyosha (x) and
  Marina (y) are a point of [0; 60]^2. A = "did not meet" = {|x - y| > 15} (two corner triangles),
  B = "someone came after 8:45" = {max(x, y) > 45} (an L-shaped strip). A and B are drawn with
  different fills, their overlap with both.
- prob-15-2-stick.svg: break a stick at u, then break the longer piece L = max(u, 1 - u) at the
  fraction t of its length. A triangle exists iff every piece is shorter than 1/2, i.e.
  1 - 1/(2L) < t < 1/(2L). The figure shades that region of the (u, t) square.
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
ORANGE_FILL = "#fed7aa"
GREEN = "#16a34a"
GREEN_FILL = "#bbf7d0"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def num(v):
    return f"{v:g}".replace(".", ",")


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

    def polygon(self, points, fill, stroke="none", opacity=1.0, width=1.2):
        d = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in points)
        return (f'<polygon points="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" '
                f'stroke-width="{width}"/>')

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')


def histogram():
    w, h = 720, 320
    out = head(w, h)
    f = lambda x: math.exp(-x)
    for left, width in ((40, 0.5), (400, 0.1)):
        p = Plot(left, 40, 290, 220, (0, 4), (0, 1.05))
        k = 0
        while (k + 1) * width <= 4 + 1e-9:
            a, b = k * width, (k + 1) * width
            prob = math.exp(-a) - math.exp(-b)
            out.append(p.bar(a, b, prob / width, BLUE_FILL, BLUE))
            k += 1
        out.append(p.line(0, 0, 4, 0, AXIS))
        out.append(p.line(0, 0, 0, 1.05, AXIS))
        for x in range(5):
            out.append(text(p.px(x), p.py(0) + 18, str(x), 13, AXIS))
        for y in (0.5, 1):
            out.append(text(p.px(0) - 6, p.py(y) + 5, num(y), 12, AXIS, "end"))
        out.append(p.curve(f, 0, 4, ORANGE))
        out.append(text(p.px(2), 24, f"ширина столбика {num(width)}", 15, INK))
        out.append(text(p.px(2.6), p.py(0.45), "p(x) = e", 15, ORANGE, "start", "italic"))
        out.append(text(p.px(2.6) + 53, p.py(0.45) - 7, "−x", 11, ORANGE, "start", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def tails():
    w, h = 560, 300
    out = head(w, h)
    p = Plot(50, 30, 470, 220, (0, 4.2), (0, 1.1))
    g = lambda t: math.exp(-t)
    steps = 200
    pts = [(0, 0)] + [(4.2 * i / steps, g(4.2 * i / steps)) for i in range(steps + 1)] + [(4.2, 0)]
    out.append(p.polygon(pts, GREEN_FILL))
    out.append(p.line(0, 0, 4.2, 0, AXIS))
    out.append(p.line(0, 0, 0, 1.1, AXIS))
    out.append(p.curve(g, 0, 4.2, GREEN))
    for x in range(5):
        out.append(text(p.px(x), p.py(0) + 18, str(x), 13, AXIS))
    out.append(text(p.px(0) - 6, p.py(1) + 5, "1", 12, AXIS, "end"))
    out.append(text(p.px(4.1), p.py(0) + 18, "t", 14, AXIS, "end", "italic"))
    out.append(text(p.px(1.2), p.py(0.62), "P(X > t)", 15, GREEN, "start", "italic"))
    out.append(text(p.px(0.55), p.py(0.18), "площадь = E X", 15, INK, "start"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def meeting():
    w, h = 460, 450
    out = head(w, h)
    p = Plot(70, 30, 360, 360, (0, 60), (0, 60))
    a_lower = [(15, 0), (60, 0), (60, 45)]
    a_upper = [(0, 15), (0, 60), (45, 60)]
    b_shape = [(45, 0), (60, 0), (60, 60), (0, 60), (0, 45), (45, 45)]
    out.append(p.polygon(b_shape, ORANGE_FILL, opacity=0.9))
    out.append(p.polygon(a_lower, BLUE_FILL, opacity=0.75))
    out.append(p.polygon(a_upper, BLUE_FILL, opacity=0.75))
    out.append(p.polygon(a_lower, "none", BLUE, width=2))
    out.append(p.polygon(a_upper, "none", BLUE, width=2))
    out.append(p.polygon(b_shape, "none", ORANGE, width=2))
    out.append(p.polygon([(0, 0), (60, 0), (60, 60), (0, 60)], "none", INK, width=1.5))
    for m, lab in ((0, "8:00"), (15, "8:15"), (30, "8:30"), (45, "8:45"), (60, "9:00")):
        out.append(text(p.px(m), p.py(0) + 18, lab, 12, AXIS))
        out.append(text(p.px(0) - 6, p.py(m) + 4, lab, 12, AXIS, "end"))
    out.append(text(p.px(30), h - 8, "Лёша", 14, INK, style="italic"))
    out.append(f'<text x="16" y="{p.py(30):.1f}" text-anchor="middle" font-size="14" font-style="italic" '
               f'fill="{INK}" transform="rotate(-90 16 {p.py(30):.1f})">Марина</text>')
    out.append(text(p.px(40), p.py(12), "A", 20, BLUE, style="italic"))
    out.append(text(p.px(12), p.py(40), "A", 20, BLUE, style="italic"))
    out.append(text(p.px(52.5), p.py(30), "B", 20, ORANGE, style="italic"))
    out.append(text(p.px(30), p.py(52.5) + 7, "B", 20, ORANGE, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def stick():
    w, h = 460, 450
    out = head(w, h)
    p = Plot(70, 30, 360, 360, (0, 1), (0, 1))
    steps = 200
    upper, lower = [], []
    for i in range(steps + 1):
        u = i / steps
        big = max(u, 1 - u)
        hi = min(1.0, 1 / (2 * big))
        lo = max(0.0, 1 - 1 / (2 * big))
        upper.append((u, hi))
        lower.append((u, lo))
    out.append(p.polygon(upper + lower[::-1], GREEN_FILL, GREEN, width=2))
    out.append(p.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "none", INK, width=1.5))
    out.append(p.line(0.5, 0, 0.5, 1, AXIS, 1, "4 3"))
    for v in (0, 0.5, 1):
        out.append(text(p.px(v), p.py(0) + 18, num(v), 12, AXIS))
        out.append(text(p.px(0) - 6, p.py(v) + 4, num(v), 12, AXIS, "end"))
    out.append(text(p.px(0.5), h - 8, "u — первый разлом", 14, INK, style="italic"))
    out.append(f'<text x="16" y="{p.py(0.5):.1f}" text-anchor="middle" font-size="14" font-style="italic" '
               f'fill="{INK}" transform="rotate(-90 16 {p.py(0.5):.1f})">t — доля большей части</text>')
    out.append(text(p.px(0.5), p.py(0.5) + 5, "треугольник", 15, GREEN))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "prob-15-1-histogram.svg").write_text(histogram(), encoding="utf-8")
    (OUT / "prob-15-1-tails.svg").write_text(tails(), encoding="utf-8")
    (OUT / "prob-15-2-meeting.svg").write_text(meeting(), encoding="utf-8")
    (OUT / "prob-15-2-stick.svg").write_text(stick(), encoding="utf-8")
