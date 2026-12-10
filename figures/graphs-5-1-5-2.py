"""Generate the graph figures of lessons 5.1 (basic notions) and 5.2 (bipartite graphs, distance layers).

Run from the repo root: python3 figures/graphs-5-1-5-2.py
It writes figures/graphs-5-1-*.svg and figures/graphs-5-2-*.svg. Standard library only.
Colours follow figures/graphs-5-3-5-4.py: grey vertices and edges, blue and green for highlighted
vertices, so the figures of section 5 look alike.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
GREY = "#6b7280"
EDGE = "#9ca3af"
BLUE = "#2563eb"
GREEN = "#16a34a"
ORANGE = "#ea580c"
INK = "#111827"
R = 15


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def line(p, q, colour=EDGE, width=3):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{colour}" stroke-width="{width}"/>'


def vertex(p, label, fill=GREY):
    return (
        f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{R}" fill="{fill}"/>'
        f'<text x="{p[0]:.1f}" y="{p[1] + 5:.1f}" text-anchor="middle" font-size="15" font-weight="600" fill="#ffffff">{label}</text>'
    )


def text(x, y, s, size=15, colour=INK, anchor="middle", weight="400"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{colour}">{s}</text>'


def basics():
    """Eight vertices, three components, the degree written next to each vertex."""
    pos = {1: (70, 70), 2: (170, 70), 3: (170, 170), 4: (70, 170), 5: (120, 25),
           6: (270, 70), 7: (270, 170), 8: (360, 120)}
    edges = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 5), (2, 5), (6, 7)]
    deg = {v: sum(v in e for e in edges) for v in pos}
    off = {1: (-30, 0), 2: (30, 0), 3: (30, 5), 4: (-30, 5), 5: (32, 4), 6: (32, 0), 7: (32, 5), 8: (0, 34)}
    out = head(420, 230)
    out += [line(pos[a], pos[b]) for a, b in edges]
    for v, p in pos.items():
        out.append(vertex(p, v))
        dx, dy = off[v]
        out.append(text(p[0] + dx, p[1] + dy + 5, str(deg[v]), 14, ORANGE, weight="600"))
    out.append(text(210, 220, "оранжевым — степени вершин; 7 рёбер, 3 компоненты", 14))
    return out


def tree():
    """A tree on 10 vertices with its six leaves in green."""
    pos = {1: (200, 40), 2: (100, 110), 3: (200, 110), 4: (300, 110), 5: (55, 185), 6: (145, 185),
           7: (300, 185), 8: (230, 255), 9: (300, 255), 10: (370, 255)}
    edges = [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (4, 7), (7, 8), (7, 9), (7, 10)]
    deg = {v: sum(v in e for e in edges) for v in pos}
    out = head(420, 300)
    out += [line(pos[a], pos[b]) for a, b in edges]
    out += [vertex(p, v, GREEN if deg[v] == 1 else GREY) for v, p in pos.items()]
    out.append(text(210, 292, "дерево: 10 вершин, 9 рёбер, листья — зелёные", 14))
    return out


def layers():
    """Distance layers L0..L3 from vertex v: edges only inside a layer or between neighbouring layers."""
    cols = [[("v", 0)], [("a", 0), ("b", 1)], [("c", 0), ("d", 1), ("e", 2)], [("f", 0), ("g", 1)]]
    pos = {}
    for i, col in enumerate(cols):
        x = 60 + 110 * i
        top = 140 - 45 * (len(col) - 1)
        for name, j in col:
            pos[name] = (x, top + 90 * j)
    edges = [("v", "a"), ("v", "b"), ("a", "b"), ("a", "c"), ("a", "d"), ("b", "e"), ("d", "e"),
             ("c", "f"), ("d", "f"), ("e", "g"), ("f", "g")]
    out = head(440, 300)
    for i in range(4):
        x = 60 + 110 * i
        out.append(f'<rect x="{x - 32}" y="22" width="64" height="236" rx="12" fill="#eff6ff" stroke="#bfdbfe"/>')
        out.append(text(x, 280, f"L{chr(0x2080 + i)}", 16, BLUE, weight="600"))
    out += [line(pos[a], pos[b]) for a, b in edges]
    out += [vertex(p, n, BLUE if n == "v" else GREY) for n, p in pos.items()]
    return out


def tyndex():
    """Layer sizes of the smallest «Тындекс» company and the four groups of layers."""
    sizes = [1, 50, 1, 49, 1, 1, 49, 1, 50, 1]
    groups = [(0, 1), (2, 4), (5, 7), (8, 9)]
    w = 44
    out = head(500, 200)
    for i, s in enumerate(sizes):
        x = 30 + w * i
        big = s > 1
        out.append(f'<rect x="{x}" y="40" width="{w - 6}" height="60" rx="8" fill="{"#dbeafe" if big else "#f3f4f6"}" stroke="{BLUE if big else EDGE}"/>')
        out.append(text(x + (w - 6) / 2, 77, str(s), 16, INK, weight="600"))
        out.append(text(x + (w - 6) / 2, 28, f"L{i}", 13, GREY))
    for a, b in groups:
        x1, x2 = 30 + w * a, 30 + w * b + w - 6
        out.append(f'<path d="M{x1} 112 L{x1} 122 L{x2} 122 L{x2} 112" fill="none" stroke="{GREEN}" stroke-width="2.5"/>')
        out.append(text((x1 + x2) / 2, 142, "≥ 51", 14, GREEN, weight="600"))
    out.append(text(250, 180, "внутри больших слоёв все знакомы; соседние слои связаны полностью", 13))
    return out


PUZZLE_ORDER = [0, 3, 1, 5, 2, 6, 4, 7]  # vertices of the 3-cube (bit strings) around a circle


def puzzle_edges():
    """Edges of the 3-cube in the labels 1..8 of the circle drawing."""
    label = {b: i + 1 for i, b in enumerate(PUZZLE_ORDER)}
    return sorted((min(label[a], label[a ^ (1 << k)]), max(label[a], label[a ^ (1 << k)]))
                  for a in range(8) for k in range(3) if a < a ^ (1 << k))


def puzzle():
    """The 3-cube drawn on a circle with crossing chords, so that it does not look bipartite."""
    pos = {i + 1: (170 + 120 * math.cos(math.radians(-90 + 45 * i)), 150 + 120 * math.sin(math.radians(-90 + 45 * i)))
           for i in range(8)}
    out = head(340, 300)
    out += [line(pos[a], pos[b]) for a, b in puzzle_edges()]
    out += [vertex(p, v) for v, p in pos.items()]
    return out


def king():
    """8x8 board: king distance from the corner a1, layers shaded alternately."""
    s = 40
    out = head(8 * s + 50, 8 * s + 50)
    for r in range(8):
        for c in range(8):
            d = max(r, c)
            x, y = 30 + c * s, 10 + (7 - r) * s
            fill = "#dbeafe" if d % 2 == 0 else "#ffffff"
            out.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill}" stroke="#d1d5db"/>')
            out.append(text(x + s / 2, y + s / 2 + 6, str(d), 16, BLUE if d == 0 else INK, weight="600" if d == 0 else "400"))
    for c in range(8):
        out.append(text(30 + c * s + s / 2, 8 * s + 32, "abcdefgh"[c], 14, GREY))
    for r in range(8):
        out.append(text(16, 10 + (7 - r) * s + s / 2 + 5, str(r + 1), 14, GREY))
    return out


FIGURES = {
    "graphs-5-1-basics": basics,
    "graphs-5-1-tree": tree,
    "graphs-5-2-layers": layers,
    "graphs-5-2-tyndex": tyndex,
    "graphs-5-2-puzzle": puzzle,
    "graphs-5-2-king": king,
}

if __name__ == "__main__":
    for name, make in FIGURES.items():
        (OUT / f"{name}.svg").write_text("\n".join(make() + ["</svg>"]) + "\n")
        print(f"wrote figures/{name}.svg")
