"""Generate the figures of lesson 6.4 (complex numbers).

Run: python3 figures/complex-6-4.py <name> > complex-6-4-<name>.svg, where <name> is one of
  plane    — the complex plane: z = a + bi as a point, its modulus r and argument φ;
  product  — multiplication as rotation: z, w and zw, the arguments add up, the moduli multiply;
  roots7   — the seven roots of z^7 = 1 at the vertices of a regular heptagon on the unit circle.
"""

import math
import sys

AXIS = "#6b7280"
MAIN = "#2563eb"
SECOND = "#16a34a"
THIRD = "#dc2626"
GUIDE = "#9ca3af"


def head(w: int, h: int) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{AXIS}"/></marker></defs>',
    ]


def axes(ox: float, oy: float, left: float, right: float, up: float, down: float) -> list[str]:
    """Real and imaginary axes through the origin (ox, oy), with arrows and labels."""
    return [
        f'<line x1="{ox - left}" y1="{oy}" x2="{ox + right}" y2="{oy}" stroke="{AXIS}" stroke-width="1.5" '
        'marker-end="url(#arr)"/>',
        f'<line x1="{ox}" y1="{oy + down}" x2="{ox}" y2="{oy - up}" stroke="{AXIS}" stroke-width="1.5" '
        'marker-end="url(#arr)"/>',
        f'<text x="{ox + right - 4}" y="{oy + 20}" font-size="15" fill="{AXIS}" text-anchor="end">Re</text>',
        f'<text x="{ox + 8}" y="{oy - up + 12}" font-size="15" fill="{AXIS}">Im</text>',
        f'<text x="{ox - 6}" y="{oy + 18}" font-size="14" fill="{AXIS}" text-anchor="end">0</text>',
    ]


def vector(ox: float, oy: float, x: float, y: float, colour: str) -> list[str]:
    return [
        f'<line x1="{ox}" y1="{oy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{colour}" stroke-width="2.5"/>',
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{colour}"/>',
    ]


def arc(ox: float, oy: float, radius: float, a0: float, a1: float, colour: str) -> str:
    """Arc of the given radius from angle a0 to a1 (radians, counter-clockwise as seen on screen)."""
    x0, y0 = ox + radius * math.cos(a0), oy - radius * math.sin(a0)
    x1, y1 = ox + radius * math.cos(a1), oy - radius * math.sin(a1)
    large = 1 if a1 - a0 > math.pi else 0
    return (
        f'<path d="M {x0:.1f} {y0:.1f} A {radius} {radius} 0 {large} 0 {x1:.1f} {y1:.1f}" fill="none" '
        f'stroke="{colour}" stroke-width="1.8"/>'
    )


def plane() -> str:
    ox, oy, unit = 60, 250, 70
    a, b = 3, 2
    x, y = ox + a * unit, oy - b * unit
    phi = math.atan2(b, a)
    out = head(380, 300)
    out += axes(ox, oy, 40, 290, 230, 30)
    out.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{oy}" stroke="{GUIDE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    out.append(f'<line x1="{x}" y1="{y}" x2="{ox}" y2="{y}" stroke="{GUIDE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    out += vector(ox, oy, x, y, MAIN)
    out.append(arc(ox, oy, 42, 0, phi, THIRD))
    lx, ly = ox + 56 * math.cos(phi / 2), oy - 56 * math.sin(phi / 2)
    out.append(f'<text x="{lx:.1f}" y="{ly + 5:.1f}" font-size="16" fill="{THIRD}">φ</text>')
    mx, my = (ox + x) / 2, (oy + y) / 2
    out.append(f'<text x="{mx - 14:.1f}" y="{my - 8:.1f}" font-size="16" fill="{MAIN}" font-weight="600">r</text>')
    out.append(f'<text x="{x - 30}" y="{y - 14}" font-size="16" fill="{MAIN}" font-weight="600">z = a + bi</text>')
    out.append(f'<text x="{x}" y="{oy + 20}" font-size="15" fill="{AXIS}" text-anchor="middle">a</text>')
    out.append(f'<text x="{ox - 8}" y="{y + 5}" font-size="15" fill="{AXIS}" text-anchor="end">b</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def product() -> str:
    ox, oy, unit = 50, 260, 95
    vectors = [  # (modulus, argument in degrees, colour, label)
        (1.5, 20, MAIN, "z"),
        (1.25, 40, SECOND, "w"),
        (1.5 * 1.25, 60, THIRD, "zw"),
    ]
    out = head(340, 300)
    out += axes(ox, oy, 30, 280, 240, 30)
    for i, (r, deg, colour, label) in enumerate(vectors):
        t = math.radians(deg)
        x, y = ox + r * unit * math.cos(t), oy - r * unit * math.sin(t)
        out += vector(ox, oy, x, y, colour)
        radius = 34 + 22 * i
        out.append(arc(ox, oy, radius, 0, t, colour))
        lt = t - math.radians(8)  # label just below its own vector, clear of the previous one
        if i == 2:  # the widest label goes next to the start of its arc, below the z vector
            lt = math.radians(5)
        tx, ty = ox + (radius + 6) * math.cos(lt), oy - (radius + 6) * math.sin(lt)
        angle = ["α", "β", "α + β"][i]
        out.append(f'<text x="{tx:.1f}" y="{ty + 5:.1f}" font-size="14" fill="{colour}">{angle}</text>')
        out.append(
            f'<text x="{x + 9:.1f}" y="{y - 6:.1f}" font-size="17" fill="{colour}" font-weight="600">{label}</text>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def roots7() -> str:
    ox, oy, radius = 165, 160, 110
    out = head(330, 320)
    out += axes(ox, oy, 150, 155, 145, 145)
    out.append(f'<circle cx="{ox}" cy="{oy}" r="{radius}" fill="none" stroke="{GUIDE}" stroke-width="1.5"/>')
    points = []
    for k in range(7):
        t = 2 * math.pi * k / 7
        points.append((ox + radius * math.cos(t), oy - radius * math.sin(t), t, k))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in points)
    out.append(f'<polygon points="{poly}" fill="#dbeafe" fill-opacity="0.6" stroke="{MAIN}" stroke-width="2"/>')
    for x, y, t, k in points:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{MAIN}"/>')
        if k == 0:
            label = "1"
        elif k == 1:
            label = "ε"
        else:
            label = f'ε<tspan dy="-7" font-size="11">{k}</tspan>'
        lx, ly = ox + (radius + 22) * math.cos(t), oy - (radius + 22) * math.sin(t)
        if k == 0:  # keep the label off the real axis
            lx, ly = ox + radius + 12, oy + 18
        out.append(
            f'<text x="{lx:.1f}" y="{ly + 5:.1f}" font-size="16" fill="{MAIN}" font-weight="600" '
            f'text-anchor="middle">{label}</text>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


FIGURES = {"plane": plane, "product": product, "roots7": roots7}

if __name__ == "__main__":
    print(FIGURES[sys.argv[1]](), end="")
