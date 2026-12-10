"""Generate the figure of lesson 8.4 (recurrences, Stolz theorem).

Run from the repo root: python3 figures/limits-8-4.py
It writes figures/limits-8-4-stolz.svg. Standard library only.

- limits-8-4-stolz.svg: the points P_n = (y_n, x_n) with y_n = n and
  x_{n+1} = x_n + 1/2 + 3(-1)^n / n, x_1 = 10. The slopes of the links P_n P_{n+1} tend to 1/2;
  the slope of the ray from the origin to P_n is x_n / y_n (rays to P_10 and P_40 are drawn), and it
  falls towards 1/2 too: the head of the broken line is forgotten. The dashed line has slope 1/2.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
ORANGE = "#ea580c"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def stolz():
    w, h, pad = 600, 340, 40
    x0, x1, y0, y1 = 0, 42, 0, 33
    px = lambda x: pad + (x - x0) / (x1 - x0) * (w - 2 * pad)
    py = lambda y: h - pad - (y - y0) / (y1 - y0) * (h - 2 * pad)
    out = head(w, h)
    for t in range(10, 41, 10):
        out.append(f'<line x1="{px(t):.1f}" y1="{py(y0):.1f}" x2="{px(t):.1f}" y2="{py(y1):.1f}" stroke="{GRID}"/>')
        out.append(text(px(t), py(0) + 18, str(t), 13, AXIS))
    for t in range(10, 31, 10):
        out.append(f'<line x1="{px(x0):.1f}" y1="{py(t):.1f}" x2="{px(x1):.1f}" y2="{py(t):.1f}" stroke="{GRID}"/>')
        out.append(text(px(0) - 8, py(t) + 4, str(t), 13, AXIS, "end"))
    out.append(f'<line x1="{px(x0):.1f}" y1="{py(0):.1f}" x2="{px(x1):.1f}" y2="{py(0):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
    out.append(f'<line x1="{px(0):.1f}" y1="{py(y0):.1f}" x2="{px(0):.1f}" y2="{py(y1):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
    out.append(text(px(x1) - 4, py(0) - 8, "yₙ", 15, AXIS, "end", "italic"))
    out.append(text(px(0) + 8, py(y1) + 14, "xₙ", 15, AXIS, "start", "italic"))

    pts = [(1, 10.0)]
    for n in range(1, 40):
        pts.append((n + 1, pts[-1][1] + 0.5 + 3 * (-1) ** n / n))
    out.append(f'<line x1="{px(0):.1f}" y1="{py(0):.1f}" x2="{px(42):.1f}" y2="{py(21):.1f}" '
               f'stroke="{AXIS}" stroke-width="1.5" stroke-dasharray="6 4"/>')
    for k, op in ((10, "0.45"), (40, "1")):
        xk, yk = pts[k - 1]
        out.append(f'<line x1="{px(0):.1f}" y1="{py(0):.1f}" x2="{px(xk):.1f}" y2="{py(yk):.1f}" '
                   f'stroke="{ORANGE}" stroke-width="2" stroke-opacity="{op}"/>')
    xn, yn = pts[-1]
    poly = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in pts)
    out.append(f'<polyline points="{poly}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    for x, y in pts:
        out.append(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="2.8" fill="{BLUE}"/>')
    x10, y10 = pts[9]
    out.append(text(px(1) + 8, py(10) - 8, "P₁", 14, BLUE, "start", "italic"))
    out.append(text(px(x10), py(y10) - 12, "P₁₀", 14, BLUE, "middle", "italic"))
    out.append(text(px(xn) + 2, py(yn) - 12, "P₄₀", 14, BLUE, "middle", "italic"))
    out.append(text(px(24), py(25.5), "звенья: наклон → 1/2", 14, BLUE, "middle"))
    out.append(text(px(30), py(10.5), "пунктир: наклон 1/2", 14, AXIS, "start"))
    out.append(text(px(4), py(28.5), "лучи OP₁₀ и OP₄₀: наклон xₙ/yₙ", 14, ORANGE, "start"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "limits-8-4-stolz.svg").write_text(stolz(), encoding="utf-8")
