"""Generate the figure of lesson 14.6 (singular value decomposition).

Run from the repo root: python3 figures/linalg-14-6.py
It writes figures/linalg-14-6-svd.svg. Standard library only.

- linalg-14-6-svd.svg: the unit circle with the right singular vectors v1, v2 of
  A = [[3, 0], [4, 5]] (left panel) and its image under A, an ellipse with half-axes
  sigma1 u1 and sigma2 u2 (right panel). sigma1 = 3 sqrt 5, sigma2 = sqrt 5,
  v1 = (1, 1)/sqrt 2, v2 = (1, -1)/sqrt 2, u1 = (1, 3)/sqrt 10, u2 = (3, -1)/sqrt 10.
  The script recomputes A v1, A v2 and checks they are orthogonal with these lengths.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#9ca3af"
BLUE = "#2563eb"
ORANGE = "#ea580c"
FILL = "#eff6ff"

A = [[3, 0], [4, 5]]


def apply(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


r2 = math.sqrt(2)
V1 = (1 / r2, 1 / r2)
V2 = (1 / r2, -1 / r2)
AV1, AV2 = apply(A, V1), apply(A, V2)
assert abs(AV1[0] * AV2[0] + AV1[1] * AV2[1]) < 1e-12
assert abs(math.hypot(*AV1) - 3 * math.sqrt(5)) < 1e-12
assert abs(math.hypot(*AV2) - math.sqrt(5)) < 1e-12


def text(x, y, s, size=15, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def arrow(x1, y1, x2, y2, colour):
    ang = math.atan2(y2 - y1, x2 - x1)
    a, w = 10, 5
    bx, by = x2 - a * math.cos(ang), y2 - a * math.sin(ang)
    px, py = -math.sin(ang) * w, math.cos(ang) * w
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{colour}" stroke-width="2.2"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{colour}"/>')


def panel(cx, cy, scale, image):
    out = []
    out.append(f'<line x1="{cx - 150}" y1="{cy}" x2="{cx + 150}" y2="{cy}" stroke="{AXIS}" stroke-width="1"/>')
    out.append(f'<line x1="{cx}" y1="{cy - 150}" x2="{cx}" y2="{cy + 150}" stroke="{AXIS}" stroke-width="1"/>')
    pts = []
    for k in range(181):
        t = 2 * math.pi * k / 180
        p = (math.cos(t), math.sin(t))
        if image:
            p = apply(A, p)
        pts.append(f"{cx + scale * p[0]:.1f},{cy - scale * p[1]:.1f}")
    out.append(f'<polygon points="{" ".join(pts)}" fill="{FILL}" stroke="{INK}" stroke-width="1.6"/>')
    return out


def build():
    w, h = 720, 360
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]
    # left: unit circle, radius 90 px
    lx, ly, ls = 170, 180, 90
    out += panel(lx, ly, ls, False)
    out.append(arrow(lx, ly, lx + ls * V1[0], ly - ls * V1[1], BLUE))
    out.append(arrow(lx, ly, lx + ls * V2[0], ly - ls * V2[1], ORANGE))
    out.append(text(lx + ls * V1[0] + 14, ly - ls * V1[1] - 8, "v₁", 17, BLUE, "start", "italic"))
    out.append(text(lx + ls * V2[0] + 14, ly - ls * V2[1] + 18, "v₂", 17, ORANGE, "start", "italic"))
    out.append(text(lx, h - 18, "единичная окружность", 14, INK))
    # middle: the map
    out.append(arrow(320, 180, 390, 180, INK))
    out.append(text(355, 166, "A", 18, INK, "middle", "italic"))
    # right: the ellipse, 1 unit = 20 px (sigma1 = 6.7 -> 134 px)
    rx, ry, rs = 540, 180, 20
    out += panel(rx, ry, rs, True)
    out.append(arrow(rx, ry, rx + rs * AV1[0], ry - rs * AV1[1], BLUE))
    out.append(arrow(rx, ry, rx + rs * AV2[0], ry - rs * AV2[1], ORANGE))
    out.append(text(rx + rs * AV1[0] + 10, ry - rs * AV1[1] + 4, "σ₁u₁", 17, BLUE, "start", "italic"))
    out.append(text(rx + rs * AV2[0] + 8, ry - rs * AV2[1] + 20, "σ₂u₂", 17, ORANGE, "start", "italic"))
    out.append(text(rx, h - 18, "образ: эллипс", 14, INK))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "linalg-14-6-svd.svg").write_text(build(), encoding="utf-8")
