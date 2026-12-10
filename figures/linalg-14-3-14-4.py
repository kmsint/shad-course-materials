"""Generate the figures of lessons 14.3 (inner product, Gram-Schmidt) and 14.4 (projections, least squares).

Run from the repo root: python3 figures/linalg-14-3-14-4.py
It writes three SVG files into figures/. Standard library only.

- linalg-14-3-gram-schmidt.svg: one Gram-Schmidt step in the plane. From v2 subtract its
  projection onto the line of u1; what is left, w2, is perpendicular to u1.
- linalg-14-4-shadow.svg: orthogonal projection onto a plane U in space, drawn in an oblique
  view: x, its shadow pr_U x in U, and the perpendicular x - pr_U x.
- linalg-14-4-least-squares.svg: the four points (0, 1), (1, 3), (2, 4), (3, 4) of the lesson
  hook, the least squares line y = 1.5 + x with its residuals, and the line y = 1 + x through
  the two extreme points. Sums of squared residuals: 1 and 2 (asserted below).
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
PLANE = "#dbeafe"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<defs>'
        + "".join(
            f'<marker id="arrow-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>'
            for name, col in (("ink", INK), ("blue", BLUE), ("orange", ORANGE), ("green", GREEN))
        )
        + "</defs>",
    ]


def text(x, y, s, size=15, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def seg(p, q, colour, width=2.0, dash="", arrow=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#arrow-{arrow})"' if arrow else ""
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
            f'stroke="{colour}" stroke-width="{width}"{d}{m}/>')


def right_angle(corner, a, b, size=12, colour=AXIS):
    """Small square at `corner` between directions to points a and b."""
    def unit(p):
        dx, dy = p[0] - corner[0], p[1] - corner[1]
        n = math.hypot(dx, dy)
        return dx / n, dy / n
    ua, ub = unit(a), unit(b)
    p1 = (corner[0] + ua[0] * size, corner[1] + ua[1] * size)
    p2 = (p1[0] + ub[0] * size, p1[1] + ub[1] * size)
    p3 = (corner[0] + ub[0] * size, corner[1] + ub[1] * size)
    return (f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" '
            f'fill="none" stroke="{colour}" stroke-width="1.3"/>')


def gram_schmidt():
    w, h = 560, 360
    out = head(w, h)
    scale, ox, oy = 80, 150, 300

    def P(x, y):
        return ox + x * scale, oy - y * scale

    v1 = (4.5, 0.9)
    v2 = (2.0, 2.4)
    c = (v1[0] * v2[0] + v1[1] * v2[1]) / (v1[0] ** 2 + v1[1] ** 2)
    pr = (c * v1[0], c * v1[1])
    w2 = (v2[0] - pr[0], v2[1] - pr[1])
    # w2 must be perpendicular to v1, or the picture lies.
    assert abs(w2[0] * v1[0] + w2[1] * v1[1]) < 1e-12

    o = P(0, 0)
    # The line spanned by u1.
    out.append(seg(P(-0.4, -0.08), P(5.4, 1.08), GRID, 1.5))
    out.append(seg(o, P(*v1), BLUE, 2.4, arrow="blue"))
    out.append(text(*P(v1[0] - 1.0, v1[1] - 0.5), "v₁ (направление u₁)", 15, BLUE, "middle"))
    out.append(seg(o, P(*v2), INK, 2.4, arrow="ink"))
    out.append(text(*P(v2[0] + 0.12, v2[1] + 0.05), "v₂", 16, INK, "start"))
    out.append(seg(o, P(*pr), ORANGE, 2.4, arrow="orange"))
    out.append(text(*P(pr[0] * 0.55, pr[1] * 0.55 - 0.3), "⟨v₂, u₁⟩ u₁", 15, ORANGE))
    out.append(seg(P(*pr), P(*v2), GREEN, 2.4, dash="7 5"))
    out.append(seg(o, P(*w2), GREEN, 2.4, arrow="green"))
    out.append(text(*P(w2[0] + 0.15, w2[1] + 0.05), "w₂ = v₂ − ⟨v₂, u₁⟩ u₁", 15, GREEN, "start"))
    out.append(right_angle(P(*pr), P(*v2), P(0, 0)))
    out.append(right_angle(o, P(*w2), P(*v1)))
    out.append(text(w / 2, 26, "Шаг Грама–Шмидта: отнять от v₂ его тень на u₁", 16, INK))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def shadow():
    w, h = 560, 380
    out = head(w, h)

    # Oblique view: x to the right, y into the page (up-right), z up.
    def P(x, y, z):
        return 90 + x * 70 + y * 42, 300 - z * 70 - y * 28

    corners = [P(-0.6, -0.8, 0), P(4.6, -0.8, 0), P(4.6, 3.6, 0), P(-0.6, 3.6, 0)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in corners)
    out.append(f'<polygon points="{pts}" fill="{PLANE}" stroke="{BLUE}" stroke-width="1.2"/>')
    out.append(text(*P(4.3, 3.1, 0), "U", 18, BLUE, "end", "italic"))
    o = P(0, 0, 0)
    xv = (3.4, 1.9, 2.6)
    p = (xv[0], xv[1], 0)
    out.append(seg(o, P(*p), ORANGE, 2.4, arrow="orange"))
    out.append(text(*P(p[0] + 0.35, p[1] - 0.2, 0), "pr<tspan baseline-shift='sub' font-size='11'>U</tspan> x", 16, ORANGE, "start"))
    out.append(seg(P(*p), P(*xv), GREEN, 2.4, dash="7 5"))
    out.append(text(*P(xv[0] + 0.12, xv[1], xv[2] / 2), "x − pr<tspan baseline-shift='sub' font-size='11'>U</tspan> x ⊥ U", 15, GREEN, "start"))
    out.append(seg(o, P(*xv), INK, 2.4, arrow="ink"))
    out.append(text(*P(xv[0] - 0.15, xv[1], xv[2] + 0.1), "x", 17, INK, "end", "italic"))
    # Another point u of U and the longer way from x to it.
    u = (1.4, 2.7, 0)
    out.append(f'<circle cx="{P(*u)[0]:.1f}" cy="{P(*u)[1]:.1f}" r="4" fill="{BLUE}"/>')
    out.append(text(*P(u[0] - 0.15, u[1] + 0.1, 0), "u", 16, BLUE, "end", "italic"))
    out.append(seg(P(*u), P(*xv), AXIS, 1.4, dash="3 4"))
    out.append(seg(P(*u), P(*p), AXIS, 1.4, dash="3 4"))
    out.append(right_angle(P(*p), P(*xv), P(*u), 11))
    out.append(text(w / 2, 26, "Тень вектора x на подпространство U — ближайшая к x точка U", 16, INK))
    out.append(text(w / 2, h - 14, "|x − u|² = |x − pr x|² + |pr x − u|² ≥ |x − pr x|²", 15, AXIS))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def least_squares():
    w, h = 560, 400
    out = head(w, h)
    xs, ys = [0, 1, 2, 3], [1, 3, 4, 4]
    best = [1.5 + x for x in xs]
    ext = [1 + x for x in xs]
    assert sum((y - b) ** 2 for y, b in zip(ys, best)) == 1
    assert sum((y - e) ** 2 for y, e in zip(ys, ext)) == 2

    left, top, pw, ph = 70, 50, 440, 280
    x0, x1, y0, y1 = -0.5, 3.5, 0, 5.5

    def P(x, y):
        return left + (x - x0) / (x1 - x0) * pw, top + ph - (y - y0) / (y1 - y0) * ph

    for y in range(0, 6):
        out.append(seg(P(x0, y), P(x1, y), GRID, 1))
        out.append(text(P(x0, y)[0] - 8, P(x0, y)[1] + 5, str(y), 13, AXIS, "end"))
    for x in range(0, 4):
        out.append(seg(P(x, y0), P(x, y1), GRID, 1))
        out.append(text(P(x, y0)[0], P(x, y0)[1] + 20, str(x), 13, AXIS))
    out.append(seg(P(x0, 1 + x0), P(x1, 1 + x1), ORANGE, 2, dash="7 5"))
    out.append(seg(P(x0, 1.5 + x0), P(x1, 1.5 + x1), BLUE, 2.4))
    for x, y, b in zip(xs, ys, best):
        out.append(seg(P(x, y), P(x, b), GREEN, 2))
    for x, y in zip(xs, ys):
        px, py = P(x, y)
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{INK}"/>')
    out.append(text(*P(-0.4, 5.1), "y = 1,5 + x: сумма квадратов 1", 14, BLUE, "start"))
    out.append(text(*P(3.45, 2.1), "y = 1 + x: сумма квадратов 2", 14, ORANGE, "end"))
    out.append(text(w / 2, 28, "Прямая МНК и прямая через крайние точки", 16, INK))
    out.append(text(w / 2, h - 10, "зелёные отрезки — невязки прямой МНК", 13, GREEN))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "linalg-14-3-gram-schmidt.svg").write_text(gram_schmidt(), encoding="utf-8")
    (OUT / "linalg-14-4-shadow.svg").write_text(shadow(), encoding="utf-8")
    (OUT / "linalg-14-4-least-squares.svg").write_text(least_squares(), encoding="utf-8")
