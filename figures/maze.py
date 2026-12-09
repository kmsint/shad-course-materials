"""Generate maze.svg: the six-room maze of ШАД 2018 (exam of 2 June, problem 8).

The layout follows the original picture: room 1 at the bottom, 2 on the right, 3 on the left,
4 top right, 5 top left, 6 in the centre. Run: python3 figures/maze.py > maze.svg
"""

POS = {1: (150, 250), 2: (250, 160), 3: (50, 160), 4: (215, 40), 5: (85, 40), 6: (150, 110)}
EDGES = [(1, 2), (1, 3), (2, 3), (2, 4), (2, 6), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6)]
R = 17


def svg() -> str:
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 290" width="300" height="290" '
        'font-family="system-ui, sans-serif">',
        '<rect width="300" height="290" fill="#ffffff"/>',
    ]
    for a, b in EDGES:
        (x1, y1), (x2, y2) = POS[a], POS[b]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#9ca3af" stroke-width="3"/>')
    for v, (x, y) in POS.items():
        fill = "#16a34a" if v == 6 else ("#2563eb" if v == 1 else "#6b7280")
        out.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}"/>')
        out.append(
            f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="17" font-weight="600" fill="#ffffff">{v}</text>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    print(svg(), end="")
