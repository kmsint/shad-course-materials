"""Generate the figures of lesson 5.5 (Euler, Hamilton and planar graphs).

Run: python3 figures/graphs-5-5.py <name> > graphs-5-5-<name>.svg, where <name> is one of
  envelope    — the «envelope» drawing: a rectangle with both diagonals and a roof (hook of 5.5);
  konigsberg  — the four land masses and seven bridges of Königsberg as a multigraph;
  k5-k33      — K5 and K3,3 side by side (the two non-planar graphs of the lesson).
"""

import sys

EDGE = "#9ca3af"
NODE = "#2563eb"
R = 15


def head(w: int, h: int) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def line(a, b) -> str:
    (x1, y1), (x2, y2) = a, b
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{EDGE}" stroke-width="3"/>'


def curve(a, b, bend: float) -> str:
    """Quadratic Bezier from a to b, its control point shifted by `bend` perpendicular to ab."""
    (x1, y1), (x2, y2) = a, b
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    length = (dx * dx + dy * dy) ** 0.5
    cx, cy = mx - dy / length * bend, my + dx / length * bend
    return (
        f'<path d="M {x1} {y1} Q {cx:.1f} {cy:.1f} {x2} {y2}" fill="none" '
        f'stroke="{EDGE}" stroke-width="3"/>'
    )


def node(p, label: str, fill: str = NODE) -> list[str]:
    x, y = p
    return [
        f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}"/>',
        f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="16" font-weight="600" '
        f'fill="#ffffff">{label}</text>',
    ]


def envelope() -> str:
    pos = {"A": (60, 270), "B": (240, 270), "C": (60, 130), "D": (240, 130), "O": (150, 200), "E": (150, 40)}
    edges = ["AB", "AC", "BD", "CD", "AO", "OD", "BO", "OC", "CE", "DE"]
    out = head(300, 310)
    out += [line(pos[a], pos[b]) for a, b in edges]
    for v, p in pos.items():
        out += node(p, v)
    out.append("</svg>")
    return "\n".join(out) + "\n"


def konigsberg() -> str:
    pos = {"A": (170, 40), "B": (170, 280), "C": (90, 160), "D": (290, 160)}
    out = head(360, 320)
    out.append(curve(pos["A"], pos["C"], 28))
    out.append(curve(pos["A"], pos["C"], -28))
    out.append(curve(pos["B"], pos["C"], 28))
    out.append(curve(pos["B"], pos["C"], -28))
    out += [line(pos["C"], pos["D"]), line(pos["A"], pos["D"]), line(pos["B"], pos["D"])]
    for v, p in pos.items():
        out += node(p, v)
    out.append(
        '<text x="180" y="312" text-anchor="middle" font-size="13" fill="#374151">'
        "A, B — берега, C, D — острова, линии — 7 мостов</text>"
    )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def k5_k33() -> str:
    import math

    out = head(560, 280)
    cx, cy, rad = 140, 135, 95
    k5 = [
        (round(cx + rad * math.sin(2 * math.pi * i / 5)), round(cy - rad * math.cos(2 * math.pi * i / 5)))
        for i in range(5)
    ]
    out += [line(k5[i], k5[j]) for i in range(5) for j in range(i + 1, 5)]
    for i, p in enumerate(k5):
        out += node(p, str(i + 1))
    top = [(340 + 80 * i, 60) for i in range(3)]
    bottom = [(340 + 80 * i, 210) for i in range(3)]
    out += [line(a, b) for a in top for b in bottom]
    for i, p in enumerate(top):
        out += node(p, "абв"[i], "#16a34a")
    for i, p in enumerate(bottom):
        out += node(p, str(i + 1))
    out.append('<text x="140" y="268" text-anchor="middle" font-size="15" fill="#374151">K₅</text>')
    out.append('<text x="420" y="268" text-anchor="middle" font-size="15" fill="#374151">K₃,₃</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


FIGURES = {"envelope": envelope, "konigsberg": konigsberg, "k5-k33": k5_k33}

if __name__ == "__main__":
    print(FIGURES[sys.argv[1]](), end="")
