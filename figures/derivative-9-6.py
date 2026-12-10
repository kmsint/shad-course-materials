"""Generate the figures of lesson 9.6 (extrema, the variational trick).

Run from the repo root: python3 figures/derivative-9-6.py
It writes figures/derivative-9-6-*.svg. Standard library only.

- derivative-9-6-box.svg: the 30 x 30 sheet with x x x squares cut out of the corners and the
  fold lines of the open box (the hook of lesson 9.6). No value of x is singled out.
- derivative-9-6-median.svg: S(x) = |x - 1| + |x - 2| + |x - 6| + |x - 7| + |x - 20| on [-1, 22],
  a broken line with kinks at the data points; the slope of each piece is written on it.
  Worked example 2 of the lesson reads its minimum off this picture.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
ORANGE = "#ea580c"
CUT = "#fde68a"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def box():
    w, h = 360, 330
    left, top, side, cut = 50, 30, 260, 56
    out = head(w, h)
    out.append(f'<rect x="{left}" y="{top}" width="{side}" height="{side}" fill="#eff6ff" stroke="{INK}" stroke-width="1.5"/>')
    for cx in (left, left + side - cut):
        for cy in (top, top + side - cut):
            out.append(f'<rect x="{cx}" y="{cy}" width="{cut}" height="{cut}" fill="{CUT}" stroke="{INK}" '
                       f'stroke-width="1.2" stroke-dasharray="5 3"/>')
    fold = f'stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="8 5"'
    a, b = left + cut, left + side - cut
    out.append(f'<line x1="{a}" y1="{top}" x2="{a}" y2="{top + side}" {fold}/>')
    out.append(f'<line x1="{b}" y1="{top}" x2="{b}" y2="{top + side}" {fold}/>')
    a, b = top + cut, top + side - cut
    out.append(f'<line x1="{left}" y1="{a}" x2="{left + side}" y2="{a}" {fold}/>')
    out.append(f'<line x1="{left}" y1="{b}" x2="{left + side}" y2="{b}" {fold}/>')
    out.append(text(left + cut / 2, top + cut / 2 + 5, "x", 16, INK, style="italic"))
    out.append(text(left + side / 2, top + side + 22, "30", 15, INK))
    out.append(text(left + side + 10, top + side / 2 + 5, "30", 15, INK, "start"))
    out.append(text(left + side / 2, top + side / 2 + 5, "дно", 15, AXIS))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def median():
    data = [1, 2, 6, 7, 20]
    s = lambda x: sum(abs(x - a) for a in data)
    w, h, pad = 620, 320, 40
    x0, x1, y0, y1 = -1, 22, 0, 80
    px = lambda x: pad + (x - x0) / (x1 - x0) * (w - 2 * pad)
    py = lambda y: h - pad - (y - y0) / (y1 - y0) * (h - 2 * pad)
    out = head(w, h)
    for t in range(0, 81, 10):
        out.append(f'<line x1="{px(x0):.1f}" y1="{py(t):.1f}" x2="{px(x1):.1f}" y2="{py(t):.1f}" stroke="{GRID}"/>')
        out.append(text(px(x0) - 6, py(t) + 4, str(t), 12, AXIS, "end"))
    out.append(f'<line x1="{px(x0):.1f}" y1="{py(0):.1f}" x2="{px(x1):.1f}" y2="{py(0):.1f}" stroke="{AXIS}" stroke-width="1.5"/>')
    for a in data:
        out.append(f'<line x1="{px(a):.1f}" y1="{py(0):.1f}" x2="{px(a):.1f}" y2="{py(s(a)):.1f}" stroke="{GRID}" stroke-dasharray="4 3"/>')
        out.append(f'<circle cx="{px(a):.1f}" cy="{py(0):.1f}" r="4" fill="{ORANGE}"/>')
        out.append(text(px(a), py(0) + 18, str(a), 13, ORANGE))
    xs = [x0] + data + [x1]
    pts = " L".join(f"{px(x):.1f},{py(s(x)):.1f}" for x in xs)
    out.append(f'<path d="M{pts}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    # Slope of each piece = (#points to the left) - (#points to the right).
    for a, b in zip(xs, xs[1:]):
        mid = (a + b) / 2
        left = sum(1 for d in data if d <= a)
        slope = left - (len(data) - left)
        label = f"{slope:+d}".replace("-", "−") if slope else "0"
        out.append(text(px(mid), py(s(mid)) - 10, label, 13, BLUE))
    out.append(text(px(9), py(70), "S(x) = Σ |x − aᵢ|", 15, BLUE, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "derivative-9-6-box.svg").write_text(box(), encoding="utf-8")
    (OUT / "derivative-9-6-median.svg").write_text(median(), encoding="utf-8")
