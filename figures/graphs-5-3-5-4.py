"""Generate the graph figures of lessons 5.3 (complement of a graph) and 5.4 (extremal problems).

Run from the repo root: python3 figures/graphs-5-3-5-4.py
It writes figures/graphs-5-3-*.svg and figures/graphs-5-4-*.svg. Standard library only.
Edge styles: graph edges are solid grey; "the other" edges (complement, second colour) are
dashed red, so the two kinds differ by line style as well as colour.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
GREY = "#6b7280"
EDGE = "#9ca3af"
RED = "#dc2626"
BLUE = "#2563eb"
GREEN = "#16a34a"
R = 15


def circle_pos(n, cx, cy, rad, start=-90.0):
    return {
        i + 1: (cx + rad * math.cos(math.radians(start + 360 * i / n)), cy + rad * math.sin(math.radians(start + 360 * i / n)))
        for i in range(n)
    }


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{GREY}"/></marker></defs>',
    ]


def line(p, q, colour=EDGE, dashed=False, width=3):
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{colour}" stroke-width="{width}"{dash}/>'


def vertex(p, label, fill=GREY):
    return (
        f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{R}" fill="{fill}"/>'
        f'<text x="{p[0]:.1f}" y="{p[1] + 5:.1f}" text-anchor="middle" font-size="15" font-weight="600" fill="#ffffff">{label}</text>'
    )


def caption(x, y, text):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="15" fill="#111827">{text}</text>'


def c5_complement():
    out = head(460, 230)
    for cx, title, step in ((115, "граф C₅", 1), (345, "его дополнение", 2)):
        pos = circle_pos(5, cx, 105, 75)
        for i in range(1, 6):
            j = (i - 1 + step) % 5 + 1
            out.append(line(pos[i], pos[j], RED if step == 2 else EDGE, dashed=step == 2))
        for v, p in pos.items():
            out.append(vertex(p, v))
        out.append(caption(cx, 215, title))
    return out


def hike():
    out = head(300, 290)
    pos = circle_pos(6, 150, 140, 105)
    missing = {(1, 2), (1, 3), (2, 3)}
    for a in range(1, 7):
        for b in range(a + 1, 7):
            out.append(line(pos[a], pos[b], RED if (a, b) in missing else EDGE, dashed=(a, b) in missing, width=2.5))
    for v, p in pos.items():
        out.append(vertex(p, v, BLUE if v <= 3 else GREY))
    return out


def ramsey_k5():
    out = head(260, 250)
    pos = circle_pos(5, 130, 125, 100)
    for a in range(1, 6):
        for b in range(a + 1, 6):
            side = (b - a) in (1, 4)
            out.append(line(pos[a], pos[b], BLUE if side else RED, dashed=not side))
    for v, p in pos.items():
        out.append(vertex(p, v))
    return out


def k44():
    out = head(300, 260)
    left = {i + 1: (70, 40 + 60 * i) for i in range(4)}
    right = {i + 5: (230, 40 + 60 * i) for i in range(4)}
    for p in left.values():
        for q in right.values():
            out.append(line(p, q, width=2))
    for v, p in {**left, **right}.items():
        out.append(vertex(p, v, BLUE if v <= 4 else GREEN))
    return out


def tournament7():
    out = head(300, 300)
    pos = circle_pos(7, 150, 150, 115)
    for a in range(1, 8):
        for d in (1, 2, 4):
            b = (a - 1 + d) % 7 + 1
            (x1, y1), (x2, y2) = pos[a], pos[b]
            dist = math.hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
            p = (x1 + ux * (R + 2), y1 + uy * (R + 2))
            q = (x2 - ux * (R + 3), y2 - uy * (R + 3))
            out.append(
                f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{EDGE}" '
                'stroke-width="2" marker-end="url(#arr)"/>'
            )
    for v, p in pos.items():
        out.append(vertex(p, v))
    return out


def multipartite():
    """K_{2,2,2}: opposite vertices of the hexagon form a part, so the missing edges are the long diagonals."""
    out = head(280, 270)
    pos = circle_pos(6, 140, 135, 105)
    colour = {1: BLUE, 4: BLUE, 2: GREEN, 5: GREEN, 3: RED, 6: RED}
    for a in range(1, 7):
        for b in range(a + 1, 7):
            if b - a != 3:
                out.append(line(pos[a], pos[b], width=2))
    for v, p in pos.items():
        out.append(vertex(p, v, colour[v]))
    return out


FIGURES = {
    "graphs-5-3-c5-complement.svg": c5_complement,
    "graphs-5-3-hike.svg": hike,
    "graphs-5-3-ramsey-k5.svg": ramsey_k5,
    "graphs-5-4-k44.svg": k44,
    "graphs-5-4-tournament7.svg": tournament7,
    "graphs-5-4-multipartite.svg": multipartite,
}


if __name__ == "__main__":
    for name, build in FIGURES.items():
        (OUT / name).write_text("\n".join(build() + ["</svg>"]) + "\n", encoding="utf-8")
        print(name)
