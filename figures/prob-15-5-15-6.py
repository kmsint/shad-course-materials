"""Generate the figures of lessons 15.5 (normal distribution, Gaussian vectors) and 15.6
(conditional expectation as the best forecast).

Run from the repo root: python3 figures/prob-15-5-15-6.py
It writes four SVG files next to this script. Standard library only; the random points use a
fixed seed, so a rerun gives the same files.

- prob-15-5-bell.svg: the standard normal density with the bands |x| <= 1, 2, 3 and their
  probabilities 68,3 %, 95,4 %, 99,7 % (computed with math.erf).
- prob-15-5-wedge.svg: 400 points of a standard Gaussian vector (X, Y) and the wedge
  {x > 0, x + y > 0}; its angle is 135 degrees, so the probability is 135 / 360 = 3/8.
- prob-15-5-ellipse.svg: 600 points of (2 Z1, Z1 + Z2) with covariance [[4, 2], [2, 2]] and the
  axes of the scatter ellipse along the eigenvectors; half-axes are 2 * sqrt(lambda) for
  lambda = 3 -+ sqrt 5.
- prob-15-6-regression.svg: 600 points of a Gaussian vector with means (1, 2) and covariance
  [[1, 1], [1, 2]] (the vector of ШАД 2023), the line E(Y | X = x) = x + 1 and a narrow strip
  around x = 1 where the points scatter around the line with variance 1.
"""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
LIGHT = "#bfdbfe"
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

    def polygon(self, points, fill, opacity=1.0):
        d = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in points)
        return f'<polygon points="{d}" fill="{fill}" fill-opacity="{opacity}" stroke="none"/>'

    def line(self, x1, y1, x2, y2, colour, width=1.5, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}"{d}/>')

    def dot(self, x, y, colour, r=2.2, opacity=0.55):
        return (f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}" '
                f'fill-opacity="{opacity}"/>')


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def bell():
    w, h = 680, 380
    out = head(w, h)
    p = Plot(50, 40, 580, 220, (-4, 4), (0, 0.42))
    shades = ["#dbeafe", "#bfdbfe", "#93c5fd"]
    for k, colour in zip((3, 2, 1), shades):
        pts = [(-k, 0)] + [(-k + 2 * k * i / 200, phi(-k + 2 * k * i / 200)) for i in range(201)] + [(k, 0)]
        out.append(p.polygon(pts, colour))
    out.append(p.polyline([(-4 + 8 * i / 400, phi(-4 + 8 * i / 400)) for i in range(401)], BLUE, 2.5))
    out.append(p.line(-4, 0, 4, 0, AXIS, 1.2))
    for x in range(-3, 4):
        out.append(p.line(x, 0, x, -0.008, AXIS, 1.2))
        label = "0" if x == 0 else (f"{x}σ" if x > 0 else f"−{-x}σ")
        out.append(text(p.px(x), p.py(0) + 20, label, 13, AXIS))
    # Probabilities of the bands, computed rather than typed.
    probs = [math.erf(k / math.sqrt(2)) for k in (1, 2, 3)]
    labels = [f"{100 * q:.1f}".replace(".", ",") + " %" for q in probs]
    ys = [p.py(0) + 46, p.py(0) + 66, p.py(0) + 86]
    for k, (lab, y) in enumerate(zip(labels, ys), start=1):
        x0, x1 = p.px(-k), p.px(k)
        out.append(f'<line x1="{x0:.1f}" y1="{y - 4:.1f}" x2="{x1:.1f}" y2="{y - 4:.1f}" '
                   f'stroke="{INK}" stroke-width="1.2"/>')
        for x in (x0, x1):
            out.append(f'<line x1="{x:.1f}" y1="{y - 9:.1f}" x2="{x:.1f}" y2="{y + 1:.1f}" '
                       f'stroke="{INK}" stroke-width="1.2"/>')
        out.append(f'<rect x="{(x0 + x1) / 2 - 34:.1f}" y="{y - 16:.1f}" width="68" height="18" '
                   'fill="#ffffff"/>')
        out.append(text((x0 + x1) / 2, y - 2, lab, 13, INK))
    out.append(text(w / 2, 24, "Плотность N(μ, σ²): доли в полосах ±σ, ±2σ, ±3σ вокруг μ", 15))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def wedge():
    w, h = 420, 420
    out = head(w, h)
    p = Plot(30, 30, 360, 360, (-3, 3), (-3, 3))
    # Wedge {x > 0, x + y > 0}: angles from -45 to 90 degrees.
    out.append(p.polygon([(0, 0), (3, -3), (3, 3), (0, 3)], LIGHT, 0.8))
    out.append(p.line(-3, 0, 3, 0, GRID, 1))
    out.append(p.line(0, -3, 0, 3, ORANGE, 2.5))
    out.append(p.line(-3, 3, 3, -3, GREEN, 2.5))
    rnd = random.Random(155)
    for _ in range(400):
        x, y = rnd.gauss(0, 1), rnd.gauss(0, 1)
        if abs(x) < 2.95 and abs(y) < 2.95:
            out.append(p.dot(x, y, INK, 1.8, 0.45))
    # Angle arc of 135 degrees.
    r = 0.7
    arc = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(-45, 91, 3)]
    out.append(p.polyline(arc, INK, 1.5))
    out.append(text(p.px(0.95), p.py(0.25), "135°", 14, INK, "start"))
    out.append(text(p.px(0.12), p.py(2.75), "x = 0", 13, ORANGE, "start"))
    out.append(text(p.px(-2.1), p.py(2.45), "x + y = 0", 13, GREEN, "start"))
    out.append(f'<rect x="{p.px(1.2):.1f}" y="{p.py(2.1):.1f}" width="104" height="44" '
               'fill="#ffffff" fill-opacity="0.85"/>')
    out.append(text(p.px(1.95), p.py(1.75), "X > 0,", 14, BLUE))
    out.append(text(p.px(1.95), p.py(1.42), "X + Y > 0", 14, BLUE))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def ellipse():
    w, h = 460, 460
    out = head(w, h)
    p = Plot(40, 30, 390, 390, (-6.5, 6.5), (-6.5, 6.5))
    out.append(p.line(-6.5, 0, 6.5, 0, GRID, 1))
    out.append(p.line(0, -6.5, 0, 6.5, GRID, 1))
    rnd = random.Random(1555)
    for _ in range(600):
        z1, z2 = rnd.gauss(0, 1), rnd.gauss(0, 1)
        x, y = 2 * z1, z1 + z2
        if abs(x) < 6.4 and abs(y) < 6.4:
            out.append(p.dot(x, y, BLUE, 2.0, 0.4))
    s5 = math.sqrt(5)
    for lam, colour in ((3 + s5, ORANGE), (3 - s5, GREEN)):
        # Eigenvector of [[4, 2], [2, 2]] for lam: (2, lam - 4).
        vx, vy = 2.0, lam - 4
        n = math.hypot(vx, vy)
        vx, vy = vx / n, vy / n
        a = 2 * math.sqrt(lam)
        out.append(p.line(-a * vx, -a * vy, a * vx, a * vy, colour, 3))
    # The ellipse x^T Sigma^{-1} x = 4 (two standard deviations along each axis).
    l1, l2 = 3 + s5, 3 - s5
    v1 = (2 / math.hypot(2, l1 - 4), (l1 - 4) / math.hypot(2, l1 - 4))
    v2 = (-v1[1], v1[0])
    pts = []
    for i in range(181):
        t = 2 * math.pi * i / 180
        a, b = 2 * math.sqrt(l1) * math.cos(t), 2 * math.sqrt(l2) * math.sin(t)
        pts.append((a * v1[0] + b * v2[0], a * v1[1] + b * v2[1]))
    out.append(p.polyline(pts, INK, 1.5))
    out.append(text(p.px(3.6), p.py(3.6), "λ₁ ≈ 5,24", 14, ORANGE, "start"))
    out.append(text(p.px(-4.6), p.py(2.6), "λ₂ ≈ 0,76", 14, GREEN, "start"))
    out.append(text(p.px(6.3), p.py(0) + 18, "x", 14, AXIS, style="italic"))
    out.append(text(p.px(0) + 14, p.py(6.3), "y", 14, AXIS, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def regression():
    w, h = 560, 420
    out = head(w, h)
    p = Plot(50, 30, 470, 330, (-2.5, 4.5), (-3, 7))
    for x in range(-2, 5):
        out.append(p.line(x, -3, x, 7, GRID, 1))
    for y in range(-2, 8, 2):
        out.append(p.line(-2.5, y, 4.5, y, GRID, 1))
    # Strip 0.9 < x < 1.1.
    out.append(p.polygon([(0.9, -3), (1.1, -3), (1.1, 7), (0.9, 7)], "#fed7aa", 0.7))
    rnd = random.Random(2023)
    for _ in range(600):
        z1, z2 = rnd.gauss(0, 1), rnd.gauss(0, 1)
        # (X, Y) with means (1, 2), Var X = 1, Cov = 1, Var Y = 2: X = 1 + z1, Y = 2 + z1 + z2.
        x, y = 1 + z1, 2 + z1 + z2
        if -2.4 < x < 4.4 and -2.9 < y < 6.9:
            colour = ORANGE if 0.9 < x < 1.1 else BLUE
            out.append(p.dot(x, y, colour, 2.0, 0.5 if colour == BLUE else 0.9))
    out.append(p.line(-2.5, -1.5, 4.5, 5.5, INK, 2.5))
    out.append(text(p.px(-2.3), p.py(6.2), "y = E(Y | X = x) = x + 1", 14, INK, "start"))
    for x in range(-2, 5):
        out.append(text(p.px(x), p.py(-3) + 18, str(x).replace("-", "−"), 12, AXIS))
    for y in range(-2, 8, 2):
        out.append(text(p.px(-2.5) - 8, p.py(y) + 4, str(y).replace("-", "−"), 12, AXIS, "end"))
    out.append(text(p.px(1.0), p.py(-3) + 38, "полоса X ≈ 1: в среднем Y ≈ 2", 13, ORANGE))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    files = {
        "prob-15-5-bell.svg": bell(),
        "prob-15-5-wedge.svg": wedge(),
        "prob-15-5-ellipse.svg": ellipse(),
        "prob-15-6-regression.svg": regression(),
    }
    for name, body in files.items():
        (OUT / name).write_text(body, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
