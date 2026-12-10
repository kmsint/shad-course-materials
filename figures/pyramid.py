"""Generate pyramid.svg: the pyramid of ШАД 2026 (online exam, problem 6, «Пирамида»).

Eight rows with 1, 2, ..., 8 cells from top to bottom, each row centred over the one below,
so every cell above the bottom row sits on two neighbouring cells. One triangle (a cell and the
two cells right under it) is highlighted, as the statement defines it.
Run: python3 figures/pyramid.py > pyramid.svg
"""

ROWS = 8
CELL = 34
PAD = 10
TRIANGLE = (5, 2)  # (row from the top, 0-based; cell in the row, 0-based) of the highlighted top cell


def svg() -> str:
    width = ROWS * CELL + 2 * PAD
    height = ROWS * CELL + 2 * PAD
    hl = {TRIANGLE, (TRIANGLE[0] + 1, TRIANGLE[1]), (TRIANGLE[0] + 1, TRIANGLE[1] + 1)}
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
    ]
    for r in range(ROWS):
        n = r + 1
        x0 = PAD + (ROWS - n) * CELL / 2
        y = PAD + r * CELL
        for c in range(n):
            fill = "#bfdbfe" if (r, c) in hl else "#ffffff"
            out.append(
                f'<rect x="{x0 + c * CELL:.1f}" y="{y}" width="{CELL}" height="{CELL}" '
                f'fill="{fill}" stroke="#374151" stroke-width="1.5"/>'
            )
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    print(svg(), end="")
