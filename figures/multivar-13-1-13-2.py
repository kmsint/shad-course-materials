"""Generate the figures of lessons 13.1 and 13.2 (gradient, extrema, homogeneous substitution).

Run from the repo root: python3 figures/multivar-13-1-13-2.py
It writes figures/multivar-13-*.svg. Standard library only.

- multivar-13-1-levels.svg: level lines of x^2 + y^2 (circles) and of xy (hyperbolas and the axes).
- multivar-13-1-gradient.svg: level lines x^2 + 4y^2 = c and gradient arrows (2x, 8y) at a few points.
- multivar-13-2-types.svg: level lines near a minimum (x^2 + y^2), a maximum (-(x^2 + y^2)) and a
  saddle (x^2 - y^2), with the arrows of the gradient pointing uphill.
- multivar-13-2-hook.svg: the disc x^2 + y^2 <= 25, the point A = (6, -8) and the line through A and
  the centre; the nearest and the farthest points of the disc from A.
- multivar-13-2-cubic.svg: the curve x^3 + y^3 = 1 drawn ray by ray (r = P(t)^(-1/3)), its asymptote
  x + y = 0 drawn as the two rays where P(t) = cos^3 t + sin^3 t vanishes.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#d1d5db"
BLUE = "#2563eb"
RED = "#dc2626"
GREEN = "#16a34a"
ORANGE = "#ea580c"
GREY = "#9ca3af"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<defs>'
        f'<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker>'
        '</defs>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


class Plot:
    """Maps math coordinates of a square window to an SVG box at (ox, oy) of size s."""

    def __init__(self, ox, oy, s, r):
        self.ox, self.oy, self.s, self.r = ox, oy, s, r

    def px(self, x):
        return self.ox + (x + self.r) / (2 * self.r) * self.s

    def py(self, y):
        return self.oy + (self.r - y) / (2 * self.r) * self.s

    def inside(self, x, y):
        return abs(x) <= self.r and abs(y) <= self.r

    def path(self, points, colour, width=2, dash=""):
        """Polyline, broken where it leaves the window."""
        out, cur = [], []
        for x, y in points:
            if self.inside(x, y):
                cur.append(f"{self.px(x):.1f},{self.py(y):.1f}")
            elif cur:
                out.append(cur)
                cur = []
        if cur:
            out.append(cur)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return [f'<polyline points="{" ".join(c)}" fill="none" stroke="{colour}" '
                f'stroke-width="{width}"{d}/>' for c in out if len(c) > 1]

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash="", marker=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#arr)"' if marker else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}{m}/>')

    def dot(self, x, y, colour, rad=4):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{rad}" fill="{colour}"/>'

    def frame(self):
        return [
            f'<rect x="{self.ox}" y="{self.oy}" width="{self.s}" height="{self.s}" fill="none" '
            f'stroke="{GRID}"/>',
            self.line(-self.r, 0, self.r, 0, AXIS, 1),
            self.line(0, -self.r, 0, self.r, AXIS, 1),
        ]


def ellipse(a, b, n=160):
    return [(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


def hyperbola_branches(c, r, n=120):
    """Branches of xy = c inside |x|, |y| <= r (c > 0: quadrants I and III; c < 0: II and IV)."""
    lo = abs(c) / r
    xs = [lo * (r / lo) ** (k / n) for k in range(n + 1)]
    s = 1 if c > 0 else -1
    return [[(x, c / x) for x in xs], [(-x, -c / x) for x in xs]] if s else []


def levels():
    w, h = 700, 360
    out = head(w, h)
    left, right = Plot(20, 20, 300, 3), Plot(380, 20, 300, 3)
    out += left.frame() + right.frame()
    for c in (1, 2, 3, 4, 5, 6, 7, 8):
        out += left.path(ellipse(math.sqrt(c), math.sqrt(c)), BLUE, 1.6)
    for c in (0.5, 1, 2, 3, 4.5, -0.5, -1, -2, -3, -4.5):
        for br in hyperbola_branches(c, 3):
            out += right.path(br, BLUE if c > 0 else ORANGE, 1.6)
    out.append(text(170, 345, "x² + y² = c", 15))
    out.append(text(530, 345, "xy = c  (синие c &gt; 0, оранжевые c &lt; 0)", 15))
    out.append("</svg>")
    return "\n".join(out)


def gradient():
    w, h = 520, 440
    out = head(w, h)
    p = Plot(40, 20, 400, 4)
    out += p.frame()
    for c in (1, 3, 6, 10, 15):
        out += p.path(ellipse(math.sqrt(c), math.sqrt(c) / 2), BLUE, 1.6)
    k = 0.12  # arrow length per unit of gradient
    for x, y in ((math.sqrt(6), 0), (0, math.sqrt(6) / 2), (1, 1), (-1.5, 1.2), (-2.5, -0.9), (1.5, -1.2)):
        gx, gy = 2 * x, 8 * y
        out.append(p.line(x, y, x + k * gx, y + k * gy, RED, 2.2, marker=True))
        out.append(p.dot(x, y, INK, 3))
    out.append(text(240, 435, "f = x² + 4y²: эллипсы — линии уровня, красные стрелки — градиент", 14))
    out.append("</svg>")
    return "\n".join(out)


def types():
    w, h = 760, 300
    out = head(w, h)
    plots = [Plot(20, 20, 220, 2), Plot(270, 20, 220, 2), Plot(520, 20, 220, 2)]
    for q in plots:
        out += q.frame()
    for c in (0.3, 0.8, 1.5, 2.4, 3.5):
        out += plots[0].path(ellipse(math.sqrt(c), math.sqrt(c)), BLUE, 1.6)
        out += plots[1].path(ellipse(math.sqrt(c), math.sqrt(c)), BLUE, 1.6)
    for c in (0.4, 1.2, 2.4):
        t = [-2 + 4 * i / 400 for i in range(401)]
        out += plots[2].path([(math.sqrt(c + y * y), y) for y in t], BLUE, 1.6)
        out += plots[2].path([(-math.sqrt(c + y * y), y) for y in t], BLUE, 1.6)
        out += plots[2].path([(x, math.sqrt(c + x * x)) for x in t], ORANGE, 1.6)
        out += plots[2].path([(x, -math.sqrt(c + x * x)) for x in t], ORANGE, 1.6)
    out += plots[2].path([(-2, -2), (2, 2)], GREY, 1.2, "4 4")
    out += plots[2].path([(-2, 2), (2, -2)], GREY, 1.2, "4 4")
    k = 0.25
    for (x, y) in ((1.2, 0), (0, 1.2), (-0.85, -0.85), (-1.2, 0.3)):
        out.append(plots[0].line(x, y, x + k * 2 * x, y + k * 2 * y, RED, 2, marker=True))
        out.append(plots[1].line(x, y, x - k * 2 * x, y - k * 2 * y, RED, 2, marker=True))
    for (x, y) in ((1.4, 0), (-1.4, 0), (0, 1.4), (0, -1.4)):
        out.append(plots[2].line(x, y, x + k * 2 * x, y - k * 2 * y, RED, 2, marker=True))
    for q in plots:
        out.append(q.dot(0, 0, INK, 4))
    out.append(text(130, 270, "минимум: x² + y²", 15))
    out.append(text(380, 270, "максимум: −(x² + y²)", 15))
    out.append(text(630, 270, "седло: x² − y²", 15))
    out.append(text(630, 292, "синие c &gt; 0, оранжевые c &lt; 0", 13, AXIS))
    out.append("</svg>")
    return "\n".join(out)


def hook():
    w, h = 460, 460
    out = head(w, h)
    p = Plot(20, 20, 420, 11)
    out += p.frame()
    out += p.path(ellipse(5, 5), BLUE, 2.2)
    # the disc itself, lightly filled
    pts = " ".join(f"{p.px(x):.1f},{p.py(y):.1f}" for x, y in ellipse(5, 5, 200))
    out.insert(4, f'<polygon points="{pts}" fill="#dbeafe" stroke="none"/>')
    ax, ay = 6, -8
    near, far = (3, -4), (-3, 4)
    out.append(p.line(far[0], far[1], ax, ay, GREY, 1.4, "5 4"))
    out.append(p.line(near[0], near[1], ax, ay, GREEN, 3))
    out.append(p.line(far[0], far[1], near[0], near[1], ORANGE, 3))
    out.append(p.dot(ax, ay, RED, 5))
    out.append(p.dot(0, 0, INK, 3))
    out.append(p.dot(*near, GREEN, 5))
    out.append(p.dot(*far, ORANGE, 5))
    out.append(text(p.px(ax) + 8, p.py(ay) + 4, "A(6; −8)", 15, RED, "start"))
    out.append(text(p.px(near[0]) + 10, p.py(near[1]) - 6, "(3; −4)", 14, GREEN, "start"))
    out.append(text(p.px(far[0]) - 10, p.py(far[1]) - 8, "(−3; 4)", 14, ORANGE, "end"))
    out.append(text(p.px(0) + 8, p.py(0) - 6, "O", 14, INK, "start"))
    out.append(text(p.px(-5.5), p.py(-6.5), "круг x² + y² ≤ 25", 14, BLUE, "start"))
    out.append("</svg>")
    return "\n".join(out)


def cubic():
    w, h = 460, 460
    out = head(w, h)
    p = Plot(20, 20, 420, 3)
    out += p.frame()
    for t in (3 * math.pi / 4, 7 * math.pi / 4):
        out.append(p.line(0, 0, 3 * math.cos(t) * 1.4, 3 * math.sin(t) * 1.4, ORANGE, 2, "2 4"))
    pts = []
    n = 4000
    a, b = -math.pi / 4, 3 * math.pi / 4  # the arc where cos^3 t + sin^3 t > 0
    for k in range(1, n):
        t = a + (b - a) * k / n
        P = math.cos(t) ** 3 + math.sin(t) ** 3
        r = P ** (-1 / 3)
        pts.append((r * math.cos(t), r * math.sin(t)))
    out += p.path(pts, BLUE, 2.6)
    for t in (0.0, math.pi / 4, math.pi / 2, -0.5, 2.0):
        P = math.cos(t) ** 3 + math.sin(t) ** 3
        r = P ** (-1 / 3)
        out.append(p.line(0, 0, r * math.cos(t), r * math.sin(t), GREY, 1, "3 3"))
        out.append(p.dot(r * math.cos(t), r * math.sin(t), BLUE, 3.5))
    out.append(text(p.px(1.2), p.py(2.3), "x³ + y³ = 1", 15, BLUE, "start"))
    out.append(text(p.px(-2.9), p.py(-2.0), "лучи θ = 3π/4 и θ = 7π/4:", 13, ORANGE, "start"))
    out.append(text(p.px(-2.9), p.py(-2.3), "там P(θ) = 0, кривая уходит", 13, ORANGE, "start"))
    out.append(text(p.px(-2.9), p.py(-2.6), "на бесконечность вдоль x + y = 0", 13, ORANGE, "start"))
    out.append("</svg>")
    return "\n".join(out)


def main():
    for name, make in (("multivar-13-1-levels", levels), ("multivar-13-1-gradient", gradient),
                       ("multivar-13-2-types", types), ("multivar-13-2-hook", hook),
                       ("multivar-13-2-cubic", cubic)):
        (OUT / f"{name}.svg").write_text(make(), encoding="utf-8")


if __name__ == "__main__":
    main()
