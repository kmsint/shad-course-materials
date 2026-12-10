"""Generate the figures of lessons 13.3 (multiple integrals) and 13.4 (line integrals).

Run from the repo root: python3 figures/multivariable-13-3-4.py
It writes figures/multivariable-13-*.svg. Standard library only.

- multivariable-13-3-rhombus.svg: the square |x|, |y| <= a in the (x, y) plane and its image,
  the rhombus |u| + |v| <= a, under u = (x + y)/2, v = (x - y)/2; matching corners are labelled.
- multivariable-13-3-polar-cell.svg: a polar grid with one highlighted cell between radii r and
  r + dr and rays theta and theta + d theta; its sides are dr and r d theta.
- multivariable-13-4-astroid.svg: the astroid x^(2/3) + y^(2/3) = 1 with the unit circle and the
  rhombus |x| + |y| = 1 for scale; the cusps are marked.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
FILL = "#dbeafe"
ORANGE = "#ea580c"
ORANGE_FILL = "#fed7aa"
LIGHT = "#9ca3af"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def line(x1, y1, x2, y2, colour=AXIS, width=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


def polygon(points, stroke, fill, width=2.5):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def rhombus():
    w, h = 690, 330
    out = head(w, h)
    s = 90  # pixels per unit a
    # left panel: square in (x, y)
    cx, cy = 165, 170
    out.append(line(cx - 140, cy, cx + 140, cy))
    out.append(line(cx, cy - 140, cx, cy + 140))
    out.append(text(cx + 140, cy - 8, "x", 15, AXIS, "end", "italic"))
    out.append(text(cx + 10, cy - 128, "y", 15, AXIS, "start", "italic"))
    sq = [(cx + s, cy - s), (cx - s, cy - s), (cx - s, cy + s), (cx + s, cy + s)]
    out.append(polygon(sq, BLUE, FILL))
    out.append(text(cx + s + 6, cy + 18, "a", 14, AXIS, "start", "italic"))
    out.append(text(cx - 8, cy - s - 6, "a", 14, AXIS, "end", "italic"))
    out.append(text(cx, 22, "|x| ≤ a, |y| ≤ a", 15, INK))
    # corners of the square and where they go: (a, a) -> (a, 0), (-a, a) -> (0, -a),
    # (-a, -a) -> (-a, 0), (a, -a) -> (0, a)
    names = ["A", "B", "C", "D"]
    for (px, py), nm in zip(sq, names):
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{ORANGE}"/>')
        dx = 12 if px > cx else -12
        dy = -8 if py < cy else 18
        out.append(text(px + dx, py + dy, nm, 14, ORANGE, "middle"))
    # arrow between panels
    out.append(line(325, 120, 375, 120, INK, 2))
    out.append(f'<polygon points="375,114 387,120 375,126" fill="{INK}"/>')
    out.append(text(356, 100, "u = (x + y)/2", 12, INK))
    out.append(text(356, 146, "v = (x − y)/2", 12, INK))
    # right panel: rhombus in (u, v)
    cx, cy = 540, 170
    out.append(line(cx - 140, cy, cx + 140, cy))
    out.append(line(cx, cy - 140, cx, cy + 140))
    out.append(text(cx + 140, cy - 8, "u", 15, AXIS, "end", "italic"))
    out.append(text(cx + 10, cy - 128, "v", 15, AXIS, "start", "italic"))
    images = [(1, 0), (0, -1), (-1, 0), (0, 1)]  # (u, v) of A, B, C, D in units of a
    rh = [(cx + u * s, cy - v * s) for u, v in images]
    out.append(polygon(rh, BLUE, FILL))
    for (px, py), nm in zip(rh, names):
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{ORANGE}"/>')
        dx = 14 if px > cx + 1 else (-14 if px < cx - 1 else 14)
        dy = 18 if py > cy + 1 else (-8 if py < cy - 1 else -8)
        out.append(text(px + dx, py + dy, nm, 14, ORANGE, "middle"))
    out.append(text(cx, 22, "|u| + |v| ≤ a", 15, INK))
    out.append(text(cx, h - 12, "dx dy = 2 du dv", 14, INK))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def polar_cell():
    w, h = 420, 400
    out = head(w, h)
    ox, oy = 60, 350  # origin near the lower-left corner
    s = 70  # pixels per unit radius
    # polar grid: arcs and rays in the first quadrant
    for k in range(1, 5):
        r = k * s
        out.append(f'<path d="M{ox + r:.1f},{oy:.1f} A{r:.1f},{r:.1f} 0 0 0 {ox:.1f},{oy - r:.1f}" '
                   f'fill="none" stroke="{GRID}" stroke-width="1.5"/>')
    for k in range(0, 7):
        t = k * math.pi / 12
        out.append(line(ox, oy, ox + 4.4 * s * math.cos(t), oy - 4.4 * s * math.sin(t), GRID, 1.5))
    out.append(line(ox, oy, ox + 4.6 * s, oy))
    out.append(line(ox, oy, ox, oy - 4.6 * s))
    # highlighted cell: r in [2.5, 3.1], theta in [30, 42] degrees
    r1, r2 = 2.5, 3.1
    t1, t2 = math.radians(30), math.radians(42)

    def pt(r, t):
        return ox + r * s * math.cos(t), oy - r * s * math.sin(t)

    a, b, c, d = pt(r1, t1), pt(r2, t1), pt(r2, t2), pt(r1, t2)
    cell = (f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} '
            f'A{r2 * s:.1f},{r2 * s:.1f} 0 0 0 {c[0]:.1f},{c[1]:.1f} L{d[0]:.1f},{d[1]:.1f} '
            f'A{r1 * s:.1f},{r1 * s:.1f} 0 0 1 {a[0]:.1f},{a[1]:.1f} Z')
    out.append(f'<path d="{cell}" fill="{ORANGE_FILL}" stroke="{ORANGE}" stroke-width="2.5"/>')
    # the ray to the cell and the radius r
    out.append(line(ox, oy, a[0], a[1], BLUE, 2, "6 4"))
    mid = pt(r1 / 2, t1)
    out.append(text(mid[0] + 6, mid[1] + 18, "r", 16, BLUE, "middle", "italic"))
    # angle arcs theta and d theta
    out.append(f'<path d="M{ox + 40:.1f},{oy:.1f} A40,40 0 0 0 {ox + 40 * math.cos(t1):.1f},'
               f'{oy - 40 * math.sin(t1):.1f}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>')
    out.append(text(ox + 52, oy - 10, "θ", 15, BLUE, "start", "italic"))
    # side labels
    side = pt((r1 + r2) / 2, t1)
    out.append(text(side[0] + 10, side[1] + 18, "dr", 15, ORANGE, "middle", "italic"))
    arc = pt(r2, (t1 + t2) / 2)
    out.append(text(arc[0] + 12, arc[1] - 4, "r dθ", 15, ORANGE, "start", "italic"))
    out.append(text(w / 2 + 30, 28, "площадь клетки ≈ r dr dθ", 15, INK))
    out.append(text(ox + 4.6 * s, oy + 20, "x", 15, AXIS, "end", "italic"))
    out.append(text(ox - 10, oy - 4.5 * s, "y", 15, AXIS, "end", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def astroid():
    w, h = 380, 380
    out = head(w, h)
    c, s = w / 2, 140
    out.append(line(c - 170, c, c + 170, c))
    out.append(line(c, c - 170, c, c + 170))
    out.append(f'<circle cx="{c:.1f}" cy="{c:.1f}" r="{s:.1f}" fill="none" stroke="{LIGHT}" '
               f'stroke-width="1.5" stroke-dasharray="5 4"/>')
    rh = [(c + s, c), (c, c - s), (c - s, c), (c, c + s)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in rh)
    out.append(f'<polygon points="{pts}" fill="none" stroke="{LIGHT}" stroke-width="1.5"/>')
    path = []
    n = 800
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        x, y = math.cos(t) ** 3, math.sin(t) ** 3
        path.append(f"{c + s * x:.1f},{c - s * y:.1f}")
    out.append(f'<path d="M{" L".join(path)} Z" fill="{FILL}" stroke="{BLUE}" stroke-width="3"/>')
    for x, y, lab, dx, dy in ((1, 0, "(1, 0)", 6, 20), (0, 1, "(0, 1)", 10, -6),
                              (-1, 0, "(−1, 0)", -6, 20), (0, -1, "(0, −1)", 10, 16)):
        out.append(f'<circle cx="{c + s * x:.1f}" cy="{c - s * y:.1f}" r="4.5" fill="{ORANGE}"/>')
        anchor = "end" if dx < 0 else "start"
        out.append(text(c + s * x + dx, c - s * y + dy, lab, 13, ORANGE, anchor))
    sup = '<tspan baseline-shift="super" font-size="10">2/3</tspan>'
    out.append(f'<text x="12" y="26" font-size="15" font-style="italic" fill="{BLUE}">'
               f'x{sup} + y{sup} = 1</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "multivariable-13-3-rhombus.svg").write_text(rhombus(), encoding="utf-8")
    (OUT / "multivariable-13-3-polar-cell.svg").write_text(polar_cell(), encoding="utf-8")
    (OUT / "multivariable-13-4-astroid.svg").write_text(astroid(), encoding="utf-8")
