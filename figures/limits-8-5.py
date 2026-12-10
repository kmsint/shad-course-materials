"""Generate the figures of lesson 8.5 (limit of a function, continuity, intermediate value theorem).

Run from the repo root: python3 figures/limits-8-5.py
It writes figures/limits-8-5-epsilon-delta.svg and figures/limits-8-5-bisection.svg. Standard library only.
Colours follow the section 5 figures: grey ink for axes, blue for the graph, orange and green for highlights.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
AXIS = "#6b7280"
BLUE = "#2563eb"
GREEN = "#16a34a"
ORANGE = "#ea580c"
INK = "#111827"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def line(p, q, colour=AXIS, width=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" '
            f'stroke="{colour}" stroke-width="{width}"{d}/>')


def text(x, y, s, size=15, colour=INK, anchor="middle", weight="400", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" font-style="{style}" fill="{colour}">{s}</text>')


def polyline(points, colour=BLUE, width=3):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"/>'


def epsilon_delta():
    """A smooth increasing graph, the band L ± ε (orange) and the band a ± δ (green).

    The graph over (a - δ, a + δ) stays inside the orange band: that is the ε–δ picture.
    """
    w, h = 460, 330
    ox, oy = 50, 290            # origin in pixels
    sx, sy = 90, 90             # pixels per unit
    f = lambda x: 0.6 + 0.35 * x + 0.12 * math.sin(2.2 * x)
    a = 2.0
    L = f(a)
    eps = 0.32
    # the largest symmetric δ that keeps the graph in the band, found numerically
    delta = 0.0
    step = 0.001
    while all(abs(f(a + s) - L) < eps for s in (delta + step, -(delta + step))):
        delta += step
    delta *= 0.92               # leave a visible margin
    X = lambda x: ox + sx * x
    Y = lambda y: oy - sy * y
    out = head(w, h)
    # bands
    out.append(f'<rect x="{X(0):.1f}" y="{Y(L + eps):.1f}" width="{X(4.4) - X(0):.1f}" '
               f'height="{Y(L - eps) - Y(L + eps):.1f}" fill="{ORANGE}" fill-opacity="0.12"/>')
    out.append(f'<rect x="{X(a - delta):.1f}" y="{Y(2.7):.1f}" width="{X(a + delta) - X(a - delta):.1f}" '
               f'height="{Y(0) - Y(2.7):.1f}" fill="{GREEN}" fill-opacity="0.12"/>')
    # band borders
    for yv in (L - eps, L + eps):
        out.append(line((X(0), Y(yv)), (X(4.4), Y(yv)), ORANGE, 1.5, "6 4"))
    for xv in (a - delta, a + delta):
        out.append(line((X(xv), Y(0)), (X(xv), Y(2.7)), GREEN, 1.5, "6 4"))
    # axes
    out.append(line((X(0), Y(0)), (X(4.5), Y(0)), AXIS, 2))
    out.append(line((X(0), Y(0)), (X(0), Y(2.8)), AXIS, 2))
    # graph, with a hollow point at a (the value at a does not matter for the limit)
    pts = [(X(x / 100), Y(f(x / 100))) for x in range(10, 431)]
    out.append(polyline(pts))
    out.append(f'<circle cx="{X(a):.1f}" cy="{Y(L):.1f}" r="5" fill="#ffffff" stroke="{BLUE}" stroke-width="2.5"/>')
    # dotted guides to the axes
    out.append(line((X(a), Y(L)), (X(a), Y(0)), AXIS, 1, "2 3"))
    out.append(line((X(a), Y(L)), (X(0), Y(L)), AXIS, 1, "2 3"))
    # labels
    out.append(text(X(a), Y(0) + 20, "a", 16, INK, style="italic"))
    out.append(text(X(a - delta), Y(0) + 20, "a − δ", 14, GREEN))
    out.append(text(X(a + delta) + 4, Y(0) + 20, "a + δ", 14, GREEN))
    out.append(text(X(0) - 8, Y(L) + 5, "L", 16, INK, anchor="end", style="italic"))
    out.append(text(X(0) - 8, Y(L + eps) + 5, "L + ε", 14, ORANGE, anchor="end"))
    out.append(text(X(0) - 8, Y(L - eps) + 5, "L − ε", 14, ORANGE, anchor="end"))
    out.append(text(X(4.4), Y(f(4.3)) - 12, "y = f(x)", 15, BLUE, anchor="end", style="italic"))
    out.append(text(w / 2 + 20, 18, "над зелёной полосой график не выходит из оранжевой", 14))
    return out


def bisection():
    """f(x) = x³ + x − 1 on [0, 1] and three halving steps drawn as nested segments under the axis."""
    w, h = 470, 340
    ox, oy = 100, 112
    sx, sy = 320, 92
    f = lambda x: x ** 3 + x - 1
    X = lambda x: ox + sx * x
    Y = lambda y: oy - sy * y
    out = head(w, h)
    out.append(line((X(-0.05), Y(0)), (X(1.08), Y(0)), AXIS, 2))
    out.append(line((X(0), Y(-1.05)), (X(0), Y(1.05)), AXIS, 2))
    pts = [(X(x / 200), Y(f(x / 200))) for x in range(0, 201)]
    out.append(polyline(pts))
    out.append(text(X(1.0) + 6, Y(f(1.0)) - 4, "f(x) = x³ + x − 1", 14, BLUE, anchor="end", style="italic"))
    out.append(text(X(0) - 6, Y(0) + 18, "0", 14, INK, anchor="end"))
    out.append(text(X(1), Y(0) + 18, "1", 14, INK))
    # halving steps; signs are computed, not typed
    a, b = 0.0, 1.0
    y0 = 252
    rows = [(a, b)]
    for _ in range(3):
        m = (a + b) / 2
        if f(m) < 0:
            a = m
        else:
            b = m
        rows.append((a, b))
    for i, (u, v) in enumerate(rows):
        y = y0 + 24 * i
        out.append(line((X(u), y), (X(v), y), GREEN if i else ORANGE, 5))
        out.append(text(X(u) - 6, y + 5, f"{u:g}".replace(".", ","), 13, INK, anchor="end"))
        out.append(text(X(v) + 6, y + 5, f"{v:g}".replace(".", ","), 13, INK, anchor="start"))
        out.append(text(X(-0.05) - 8, y + 5, f"шаг {i}", 13, AXIS, anchor="end"))
    out.append(text(w / 2, y0 - 16, "на каждом шаге оставляем половину, где f меняет знак", 14))
    return out


def save(name, parts):
    (OUT / name).write_text("\n".join(parts + ["</svg>"]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    save("limits-8-5-epsilon-delta.svg", epsilon_delta())
    save("limits-8-5-bisection.svg", bisection())
