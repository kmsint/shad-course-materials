"""Generate the figures of lessons 9.1 (derivative, rules) and 9.2 (sign of the derivative).

Run from the repo root: python3 figures/deriv-9-1-9-2.py
It writes figures/deriv-9-1-*.svg and figures/deriv-9-2-*.svg. Standard library only.

- deriv-9-1-secants.svg: y = x^2 with secants through (1, 1) for h = 1.4, 0.8, 0.35 turning
  towards the tangent y = 2x - 1.
- deriv-9-1-reflection.svg: y = e^x and its mirror image y = ln x in the line y = x; the tangent
  at (1, e) has slope e, its mirror image at (e, 1) has slope 1/e.
- deriv-9-2-cubic.svg: y = x^3 - 3x, rising parts (f' > 0) and the falling part (f' < 0) in
  different colours, extrema at x = -1 and x = 1.
- deriv-9-2-lnx-over-x.svg: y = ln x / x with its maximum at x = e and the point x = pi marked.
- deriv-9-2-fprime-worked.svg: the graph of f'(x) = 0.6 (x + 2)(3 - x) x^2 / (1 + x^2) on [-3, 4]
  (sign change - to + at -2, touching zero at 0, sign change + to - at 3). Lesson 9.2, worked 3.
- deriv-9-2-fprime-problem.svg: the graph of g'(x) = 0.6 (x - 1)(x - 5)(x - 3)^2 / (1 + (x - 3)^2)
  on [0, 6] (+ to - at 1, touching zero from below at 3, - to + at 5). Lesson 9.2, problem 13.
The sign patterns of both f' graphs are asserted below, so a change of formula cannot silently
change the answers of the lesson.
"""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#111827"
AXIS = "#6b7280"
GRID = "#e5e7eb"
BLUE = "#2563eb"
LIGHT = "#9ca3af"
ORANGE = "#ea580c"
GREEN = "#16a34a"


def head(w, h):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]


def text(x, y, s, size=14, colour=INK, anchor="middle", style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-style="{style}" fill="{colour}">{s}</text>')


def fmt(t):
    s = f"{t:g}"
    return s.replace(".", ",").replace("-", "−")


class Plot:
    """Maps math coordinates to the SVG canvas."""

    def __init__(self, w, h, pad, xr, yr):
        self.w, self.h, self.pad = w, h, pad
        self.x0, self.x1 = xr
        self.y0, self.y1 = yr

    def px(self, x):
        return self.pad + (x - self.x0) / (self.x1 - self.x0) * (self.w - 2 * self.pad)

    def py(self, y):
        return self.h - self.pad - (y - self.y0) / (self.y1 - self.y0) * (self.h - 2 * self.pad)

    def path(self, f, a, b, steps=400):
        pts = []
        for i in range(steps + 1):
            x = a + (b - a) * i / steps
            pts.append(f"{self.px(x):.1f},{self.py(f(x)):.1f}")
        return "M" + " L".join(pts)

    def line(self, x1, y1, x2, y2, colour, width=1.5, extra=""):
        return (f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" x2="{self.px(x2):.1f}" '
                f'y2="{self.py(y2):.1f}" stroke="{colour}" stroke-width="{width}" {extra}/>')

    def dot(self, x, y, colour, r=5):
        return f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" r="{r}" fill="{colour}"/>'

    def axes(self, xticks, yticks, ylabel_x=0):
        out = []
        for t in xticks:
            out.append(self.line(t, self.y0, t, self.y1, GRID, 1))
            out.append(text(self.px(t), self.py(0) + 18, fmt(t), 13, AXIS))
        for t in yticks:
            out.append(self.line(self.x0, t, self.x1, t, GRID, 1))
            if t != 0:
                out.append(text(self.px(ylabel_x) - 8, self.py(t) + 4, fmt(t), 13, AXIS, "end"))
        out.append(self.line(self.x0, 0, self.x1, 0, AXIS))
        if self.x0 <= 0 <= self.x1:
            out.append(self.line(0, self.y0, 0, self.y1, AXIS))
        return out


def clip(p, f):
    """Clamp a function to the plot's y-range so steep curves do not leave the canvas."""
    return lambda x: max(p.y0, min(p.y1, f(x)))


def straight(p, x0, y0, slope, colour, width, extra=""):
    """The part of the line through (x0, y0) with the given slope that lies inside the plot."""
    xs = [p.x0, p.x1]
    if slope:
        xs += [x0 + (p.y0 - y0) / slope, x0 + (p.y1 - y0) / slope]
    xs = sorted(x for x in xs if p.x0 <= x <= p.x1)
    pts = [x for x in xs if p.y0 - 1e-9 <= y0 + slope * (x - x0) <= p.y1 + 1e-9]
    a, b = pts[0], pts[-1]
    return p.line(a, y0 + slope * (a - x0), b, y0 + slope * (b - x0), colour, width, extra)


def secants():
    w, h = 480, 400
    p = Plot(w, h, 36, (-0.6, 2.6), (-1.5, 6))
    out = head(w, h)
    out += p.axes([-0.5, 0.5, 1, 1.5, 2, 2.5], [-1, 1, 2, 3, 4, 5, 6])
    for hh in (1.4, 0.8, 0.35):
        out.append(straight(p, 1, 1, 2 + hh, LIGHT, 1.5, 'stroke-dasharray="6 4"'))
        out.append(p.dot(1 + hh, (1 + hh) ** 2, LIGHT, 4))
    out.append(straight(p, 1, 1, 2, ORANGE, 2.5))
    top = math.sqrt(p.y1)
    out.append(f'<path d="{p.path(lambda x: x * x, -0.6, top)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(p.dot(1, 1, INK))
    out.append(text(p.px(2.05), p.py(5.3), "y = x²", 15, BLUE, "end", "italic"))
    out.append(text(p.px(1.7), p.py(1.3), "y = 2x − 1", 14, ORANGE, "start", "italic"))
    out.append(text(p.px(0.95), p.py(1) - 12, "(1; 1)", 13, INK, "end"))
    out.append(text(p.px(-0.5), p.py(5.6), "серые — секущие", 13, AXIS, "start", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def reflection():
    w, h = 440, 440
    p = Plot(w, h, 36, (-2, 4), (-2, 4))
    out = head(w, h)
    out += p.axes([-1, 1, 2, 3, 4], [-1, 1, 2, 3, 4], ylabel_x=0)
    out.append(p.line(-2, -2, 4, 4, LIGHT, 1.5, 'stroke-dasharray="6 4"'))
    out.append(f'<path d="{p.path(clip(p, math.exp), -2, 1.4)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(f'<path d="{p.path(clip(p, math.log), 0.14, 4)}" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    e = math.e
    out.append(f'<path d="{p.path(clip(p, lambda x: e + e * (x - 1)), 0.0, 1.45, 2)}" fill="none" '
               f'stroke="{ORANGE}" stroke-width="2"/>')
    out.append(f'<path d="{p.path(clip(p, lambda x: 1 + (x - e) / e), -0.5, 4, 2)}" fill="none" '
               f'stroke="{ORANGE}" stroke-width="2"/>')
    out.append(p.dot(1, e, INK))
    out.append(p.dot(e, 1, INK))
    out.append(text(p.px(-1.0), p.py(0.75), "y = eˣ", 15, BLUE, style="italic"))
    out.append(text(p.px(3.5), p.py(1.6) , "y = ln x", 15, GREEN, style="italic"))
    out.append(text(p.px(3.4), p.py(3.6), "y = x", 13, AXIS, "end", "italic"))
    out.append(text(p.px(1.12), p.py(e) + 4, "наклон e", 13, ORANGE, "start"))
    out.append(text(p.px(e) + 6, p.py(1) + 20, "наклон 1/e", 13, ORANGE, "start"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def cubic():
    w, h = 480, 360
    p = Plot(w, h, 36, (-2.3, 2.3), (-3, 3))
    out = head(w, h)
    out += p.axes([-2, -1, 1, 2], [-2, -1, 1, 2])
    f = lambda x: x ** 3 - 3 * x
    edge = 2.1  # x^3 - 3x reaches 3 at x = 2.1038, the top of the plot
    out.append(f'<path d="{p.path(f, -edge, -1)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(f'<path d="{p.path(f, -1, 1)}" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    out.append(f'<path d="{p.path(f, 1, edge)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(p.dot(-1, 2, INK))
    out.append(p.dot(1, -2, INK))
    out.append(text(p.px(-1.4), p.py(-1.0), "f′ &gt; 0", 14, BLUE, style="italic"))
    out.append(text(p.px(0.25), p.py(0.9), "f′ &lt; 0", 14, ORANGE, style="italic"))
    out.append(text(p.px(1.4), p.py(1.0), "f′ &gt; 0", 14, BLUE, style="italic"))
    out.append(text(p.px(-1), p.py(2) - 12, "максимум", 13, INK))
    out.append(text(p.px(1), p.py(-2) + 22, "минимум", 13, INK))
    out.append(text(p.px(-2.2), p.py(2.6), "y = x³ − 3x", 14, INK, "start", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def lnx_over_x():
    w, h = 520, 300
    p = Plot(w, h, 40, (0, 10), (-0.3, 0.5))
    out = head(w, h)
    out += p.axes([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [-0.2, 0.1, 0.2, 0.3, 0.4])
    f = lambda x: math.log(x) / x
    out.append(f'<path d="{p.path(f, 0.79, 10)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    e = math.e
    out.append(p.line(e, 0, e, f(e), LIGHT, 1.5, 'stroke-dasharray="5 4"'))
    out.append(p.line(math.pi, 0, math.pi, f(math.pi), LIGHT, 1.5, 'stroke-dasharray="5 4"'))
    out.append(p.dot(e, f(e), ORANGE))
    out.append(p.dot(math.pi, f(math.pi), INK))
    out.append(text(p.px(e) - 6, p.py(f(e)) - 10, "x = e", 13, ORANGE, "end"))
    out.append(text(p.px(math.pi) + 8, p.py(f(math.pi)) - 8, "x = π", 13, INK, "start"))
    out.append(text(p.px(7.5), p.py(0.33), "y = ln x / x", 15, BLUE, style="italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def fprime_worked(x):
    return 0.6 * (x + 2) * (3 - x) * x * x / (1 + x * x)


def fprime_problem(x):
    return 0.6 * (x - 1) * (x - 5) * (x - 3) ** 2 / (1 + (x - 3) ** 2)


def sign_pattern(f, a, b):
    """Signs of f on the grid of step 0.001 (it contains every integer), runs merged: e.g. '-0+0+'.
    Exact zeros show as '0'."""
    n = round((b - a) * 1000)
    runs = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        v = f(x)
        s = "0" if abs(v) < 1e-12 else ("+" if v > 0 else "-")
        if not runs or runs[-1] != s:
            runs.append(s)
    return "".join(runs)


# f' of worked 3: - on [-3, -2), + on (-2, 0), touches 0 at 0, + on (0, 3), - on (3, 4].
assert sign_pattern(fprime_worked, -3, 4) == "-0+0+0-", sign_pattern(fprime_worked, -3, 4)
# g' of problem 13: + on [0, 1), - on (1, 3), touches 0 at 3, - on (3, 5), + on (5, 6].
assert sign_pattern(fprime_problem, 0, 6) == "+0-0-0+", sign_pattern(fprime_problem, 0, 6)


def fprime_graph(f, xr, yr, xticks, yticks, label):
    w, h = 520, 340
    p = Plot(w, h, 40, xr, yr)
    out = head(w, h)
    out += p.axes(xticks, yticks, ylabel_x=xr[0])
    out.append(f'<path d="{p.path(f, xr[0], xr[1], 700)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    out.append(p.dot(xr[0], f(xr[0]), BLUE, 4))
    out.append(p.dot(xr[1], f(xr[1]), BLUE, 4))
    out.append(text(p.px(xr[0]) + 10, p.py(yr[1]) + 18, label, 15, BLUE, "start", "italic"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "deriv-9-1-secants.svg").write_text(secants(), encoding="utf-8")
    (OUT / "deriv-9-1-reflection.svg").write_text(reflection(), encoding="utf-8")
    (OUT / "deriv-9-2-cubic.svg").write_text(cubic(), encoding="utf-8")
    (OUT / "deriv-9-2-lnx-over-x.svg").write_text(lnx_over_x(), encoding="utf-8")
    (OUT / "deriv-9-2-fprime-worked.svg").write_text(
        fprime_graph(fprime_worked, (-3, 4), (-3.6, 2.6), [-3, -2, -1, 1, 2, 3, 4], [-3, -2, -1, 1, 2],
                     "y = f′(x)"), encoding="utf-8")
    (OUT / "deriv-9-2-fprime-problem.svg").write_text(
        fprime_graph(fprime_problem, (0, 6), (-1.4, 3), [1, 2, 3, 4, 5, 6], [-1, 1, 2, 3],
                     "y = g′(x)"), encoding="utf-8")
