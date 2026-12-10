"""Generate the figure of lesson 16.6 (mixed practice of section 16): four candidate kingdoms
for the ШАД 2019 «Грок» problem about the shuttle search for the diameter.

Run from the repo root: python3 figures/crossroads-16-6.py
It writes figures/crossroads-16-6-grok.svg. Standard library only.
All four graphs use the same vertex positions, so they differ only by edges. Which of them is the
counterexample is decided in the lesson, and its .check.py-style verification lives in the course
repo next to the step (16-crossroads-ml/06-*/).
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
EDGE = "#6b7280"
VERTEX = "#2563eb"
R = 15

# Panels: letter, edges. Keep in sync with the choice step of lesson 16.6.
PANELS = [
    ("А", [(1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]),  # K4 without edge 1-2
    ("Б", [(1, 2), (1, 3), (1, 4)]),  # star with centre 1
    ("В", [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]),  # K4 without edge 3-4
    ("Г", [(1, 2), (1, 3), (3, 4)]),  # path 2-1-3-4
]

# 1 top-left, 2 top-right, 3 bottom-right, 4 bottom-left inside a 150x150 panel.
POS = {1: (30, 30), 2: (120, 30), 3: (120, 120), 4: (30, 120)}
PANEL_W = 170
TOP = 40


def panel(k, letter, edges):
    ox = 15 + k * PANEL_W
    out = [
        f'<text x="{ox + 75}" y="24" text-anchor="middle" font-size="18" font-weight="700" fill="#111827">{letter}</text>'
    ]
    for a, b in edges:
        (x1, y1), (x2, y2) = POS[a], POS[b]
        out.append(
            f'<line x1="{ox + x1}" y1="{TOP + y1}" x2="{ox + x2}" y2="{TOP + y2}" stroke="{EDGE}" stroke-width="3"/>'
        )
    for v, (x, y) in POS.items():
        out.append(f'<circle cx="{ox + x}" cy="{TOP + y}" r="{R}" fill="{VERTEX}"/>')
        out.append(
            f'<text x="{ox + x}" y="{TOP + y + 5}" text-anchor="middle" font-size="15" font-weight="600" '
            f'fill="#ffffff">{v}</text>'
        )
    return out


def grok():
    w, h = 15 * 2 + PANEL_W * 4 - 20, TOP + 160
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]
    for k, (letter, edges) in enumerate(PANELS):
        out += panel(k, letter, edges)
    out.append("</svg>")
    return out


if __name__ == "__main__":
    (OUT / "crossroads-16-6-grok.svg").write_text("\n".join(grok()) + "\n", encoding="utf-8")
