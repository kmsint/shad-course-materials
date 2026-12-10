"""Generate the figures of lessons 15.3 (order statistics) and 15.4 (convolution).

Run from the repo root: python3 figures/prob-15-3-15-4.py
It writes two SVG files next to this script. Standard library only.

- prob-15-3-spacings.svg: n + 1 = 4 random points on a circle of length 1. Cutting the circle at
  one of them (the black one) turns it into the segment [0; 1] with n = 3 random points, and the
  four arcs become the four parts of the segment. All points on the circle are equal, so the
  four arcs - hence the four parts - have the same distribution.
- prob-15-4-convolution.svg: left, the unit square of (X, Y) with the lines x + y = z for
  z = 0,5 and z = 1,5; the length of the segment inside the square is the density of X + Y up
  to a factor of sqrt 2. Right, the triangle density of X + Y.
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


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def arc_path(cx, cy, r, a0, a1):
    """SVG path of the arc from angle a0 to a1 (radians, counter-clockwise in math terms)."""
    x0, y0 = cx + r * math.cos(a0), cy - r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy - r * math.sin(a1)
    large = 1 if (a1 - a0) % (2 * math.pi) > math.pi else 0
    return f"M {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 0 {x1:.1f} {y1:.1f}"


def spacings():
    w, h = 680, 290
    out = head(w, h)
    # Fixed "random-looking" positions on the circle of length 1, measured from the cut point.
    pos = [0.0, 0.22, 0.47, 0.81]
    colours = [BLUE, ORANGE, GREEN, PURPLE]
    names = ["A", "B", "C", "D"]
    cx, cy, r = 150, 150, 95
    for i in range(4):
        a0 = 2 * math.pi * pos[i] + math.pi / 2
        a1 = 2 * math.pi * (pos[(i + 1) % 4] if i < 3 else 1.0) + math.pi / 2
        out.append(f'<path d="{arc_path(cx, cy, r, a0, a1)}" fill="none" stroke="{colours[i]}" '
                   'stroke-width="6" stroke-linecap="butt"/>')
        mid = (a0 + a1) / 2
        out.append(text(cx + (r + 22) * math.cos(mid), cy - (r + 22) * math.sin(mid) + 5,
                        names[i], 15, colours[i]))
    for k, p in enumerate(pos):
        a = 2 * math.pi * p + math.pi / 2
        fill = INK if k == 0 else "#ffffff"
        out.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy - r * math.sin(a):.1f}" r="6" '
                   f'fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    out.append(text(cx, h - 18, "4 точки на окружности длины 1", 14, AXIS))

    # Arrow.
    out.append(f'<line x1="285" y1="150" x2="345" y2="150" stroke="{AXIS}" stroke-width="2"/>')
    out.append(f'<polygon points="345,144 357,150 345,156" fill="{AXIS}"/>')
    out.append(text(320, 136, "разрезать", 13, AXIS))
    out.append(text(320, 172, "в чёрной", 13, AXIS))

    # Unrolled segment.
    left, right, y = 380, 650, 150
    for i in range(4):
        x0 = left + (right - left) * pos[i]
        x1 = left + (right - left) * (pos[i + 1] if i < 3 else 1.0)
        out.append(f'<line x1="{x0:.1f}" y1="{y}" x2="{x1:.1f}" y2="{y}" stroke="{colours[i]}" '
                   'stroke-width="6"/>')
        out.append(text((x0 + x1) / 2, y - 16, names[i], 15, colours[i]))
    for k, p in enumerate(pos + [1.0]):
        x = left + (right - left) * p
        if k in (0, 4):
            out.append(f'<line x1="{x:.1f}" y1="{y - 10}" x2="{x:.1f}" y2="{y + 10}" stroke="{INK}" '
                       'stroke-width="2"/>')
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y}" r="6" fill="#ffffff" stroke="{INK}" '
                       'stroke-width="2"/>')
    out.append(text(left, y + 32, "0", 14, AXIS))
    out.append(text(right, y + 32, "1", 14, AXIS))
    out.append(text((left + right) / 2, h - 18, "3 точки на отрезке: 4 части", 14, AXIS))
    out.append(text(w / 2, 26, "Части A, B, C, D распределены одинаково", 16, INK))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def convolution():
    w, h = 680, 330
    out = head(w, h)
    # Left: unit square of (X, Y).
    s0x, s0y, side = 60, 270, 200

    def sq(x, y):
        return s0x + side * x, s0y - side * y

    x0, y0 = sq(0, 0)
    out.append(f'<rect x="{x0:.1f}" y="{y0 - side:.1f}" width="{side}" height="{side}" fill="#eff6ff" '
               f'stroke="{INK}" stroke-width="1.5"/>')
    for z, colour in ((0.5, ORANGE), (1.5, GREEN)):
        if z <= 1:
            a, b = sq(0, z), sq(z, 0)
        else:
            a, b = sq(z - 1, 1), sq(1, z - 1)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
                   f'stroke="{colour}" stroke-width="4"/>')
        # The labels sit next to their lines without crossing them.
        lx, ly = sq(0.50, 0.12) if z < 1 else sq(0.40, 0.62)
        out.append(text(lx, ly, f"x + y = {str(z).replace('.', ',')}", 13, colour, "start"))
    out.append(text(s0x - 10, s0y + 5, "0", 13, AXIS, "end"))
    out.append(text(s0x + side, s0y + 20, "1", 13, AXIS))
    out.append(text(s0x - 10, s0y - side + 5, "1", 13, AXIS, "end"))
    out.append(text(s0x + side / 2, s0y + 22, "x", 14, AXIS, style="italic"))
    out.append(text(s0x - 24, s0y - side / 2, "y", 14, AXIS, style="italic"))
    out.append(text(s0x + side / 2, 30, "Квадрат значений (X, Y)", 15, INK))

    # Right: triangle density of X + Y on [0; 2].
    p0x, p0y, pw, ph = 380, 270, 260, 200

    def pt(z, p):
        return p0x + pw * z / 2, p0y - ph * p / 1.0

    for p in (0.5, 1.0):
        a, b = pt(0, p), pt(2, p)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
                   f'stroke="{GRID}" stroke-width="1"/>')
        out.append(text(a[0] - 8, a[1] + 5, str(p).replace(".", ",").replace(",0", ""), 13, AXIS, "end"))
    a, b = pt(0, 0), pt(2, 0)
    out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0] + 10:.1f}" y2="{b[1]:.1f}" '
               f'stroke="{AXIS}" stroke-width="1.5"/>')
    tri = " ".join(f"{pt(z, 1 - abs(z - 1))[0]:.1f},{pt(z, 1 - abs(z - 1))[1]:.1f}" for z in (0, 1, 2))
    out.append(f'<polyline points="{tri}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for z, colour in ((0.5, ORANGE), (1.5, GREEN)):
        x, y = pt(z, 1 - abs(z - 1))
        bx, by = pt(z, 0)
        out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{colour}" '
                   'stroke-width="2" stroke-dasharray="5 4"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{colour}"/>')
    for z in (0, 0.5, 1, 1.5, 2):
        x, y = pt(z, 0)
        out.append(text(x, y + 20, str(z).replace(".", ","), 13, AXIS))
    out.append(text(p0x + pw / 2, p0y + 42, "z", 14, AXIS, style="italic"))
    out.append(text(p0x + pw / 2, 30, "Плотность X + Y: треугольник", 15, INK))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "prob-15-3-spacings.svg").write_text(spacings(), encoding="utf-8")
    (OUT / "prob-15-4-convolution.svg").write_text(convolution(), encoding="utf-8")
