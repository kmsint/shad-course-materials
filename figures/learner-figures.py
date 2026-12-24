"""Figures added after the learner review: sections 2, 3, 5, 8 and 11 of the course.

Run: python3 figures/learner-figures.py <root of the shad_course repo>
Every svg is written next to the step that shows it. Standard library only. Colours as in figures/graphs-5-1-5-2.py.
"""

import math
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
assert (ROOT / "course.yaml").exists(), "pass the root of the shad_course repo"
GREY, EDGE, BLUE, ORANGE, INK, GREEN = "#6b7280", "#9ca3af", "#2563eb", "#ea580c", "#111827", "#16a34a"
PALE_BLUE, PALE_ORANGE, PALE_GREEN, LIGHT = "#dbeafe", "#ffedd5", "#dcfce7", "#e5e7eb"


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="system-ui, sans-serif">\n<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def save(step, name, w, h, body):
    md = ROOT / f"{step}.md"
    assert md.exists(), md
    (md.parent / f"{md.stem}.{name}.svg").write_text(svg(w, h, body), encoding="utf-8")


def line(p, q, c=EDGE, w=3, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}"{d}/>'


def text(x, y, s, size=15, c=INK, anchor="middle", weight="400"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{c}">{s}</text>'


def dot(p, c=INK, r=6):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}"/>'


def rect(x, y, w, h, fill, stroke="#ffffff", sw=1):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def poly(points, fill, stroke="none", sw=2, op=1):
    return (f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="{fill}" fill-opacity="{op}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def head_at(q, ang, c, size=10):
    """Arrow head with its tip at q, pointing along ang."""
    a, b = ang + 2.65, ang - 2.65
    return poly([q, (q[0] + size * math.cos(a), q[1] + size * math.sin(a)), (q[0] + size * math.cos(b), q[1] + size * math.sin(b))], c)


def arrow(p, q, c=BLUE, w=3, dash=""):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    end = (q[0] - 7 * math.cos(ang), q[1] - 7 * math.sin(ang))
    return line(p, end, c, w, dash) + head_at(q, ang, c)


def curve(p, m, q, c, w=2):
    """Quadratic curve p-q with the control point m and an arrow head."""
    return (f'<path d="M {p[0]:.1f} {p[1]:.1f} Q {m[0]:.1f} {m[1]:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
            + head_at(q, math.atan2(q[1] - m[1], q[0] - m[0]), c, 9))


def circle(c, r, col=EDGE, w=2, fill="none", op=1):
    return f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}"/>'


# ---------------------------------------------------------------- section 2
def maps():
    """2.2: injection, surjection, bijection as arrows between dots."""
    panels = [("инъекция", "не сюръекция", 3, 4, [0, 1, 3]), ("сюръекция", "не инъекция", 4, 3, [0, 1, 1, 2]),
              ("биекция", "и то и другое", 3, 3, [1, 0, 2])]
    ys = lambda n: [95 + (i - (n - 1) / 2) * 36 for i in range(n)]
    b = []
    for k, (title, note, n, m, f) in enumerate(panels):
        left, right, mid = k * 200 + 50, k * 200 + 150, k * 200 + 100
        b += [text(left, 20, "A", 15, GREY), text(right, 20, "B", 15, GREY)]
        ya, yb = ys(n), ys(m)
        for i, j in enumerate(f):
            d = math.hypot(100, yb[j] - ya[i])
            ux, uy = 100 / d, (yb[j] - ya[i]) / d
            b.append(arrow((left + ux * 9, ya[i] + uy * 9), (right - ux * 11, yb[j] - uy * 11), BLUE, 2))
        b += [dot((left, y), GREY, 9) for y in ya]
        b += [circle((right, y), 9, EDGE, 2, GREY if j in f else "#ffffff") for j, y in enumerate(yb)]
        b += [text(mid, 195, title, 16, INK, weight="600"), text(mid, 217, note, 14, GREY)]
    save("02-math-language/02-sets-maps/04-maps", "arrows", 600, 235, b)


def windmill():
    """2.4: four rectangles a x b inside the square with side a + b."""
    a, b_, u, x0, y0 = 3, 7, 25, 45, 40
    R = lambda x, y, w, h, c: rect(x0 + x * u, y0 + y * u, w * u, h * u, c, INK, 1.5)
    b = [R(0, 0, b_, a, PALE_BLUE), R(b_, 0, a, b_, PALE_ORANGE), R(a, b_, b_, a, PALE_BLUE), R(0, a, a, b_, PALE_ORANGE),
         R(a, a, b_ - a, b_ - a, "#ffffff")]
    b += [text(x0 + 3.5 * u, y0 - 10, "b", 17), text(x0 + 8.5 * u, y0 - 10, "a", 17),
          text(x0 - 14, y0 + 1.5 * u + 5, "a", 17), text(x0 - 14, y0 + 6.5 * u + 5, "b", 17),
          text(x0 + 5 * u, y0 + 5 * u - 3, "дырка", 14, GREY), text(x0 + 5 * u, y0 + 5 * u + 16, "|a − b|", 14, GREY),
          text(x0 + 5 * u, y0 + 10 * u + 28, "(a + b)² = 4ab + (a − b)²", 16)]
    save("02-math-language/04-inequalities/04-am-gm", "windmill", 340, 330, b)


def unit_circle():
    """2.5: the angles pi/6, pi/4, pi/3 with their coordinates."""
    c, r = (165, 180), 130
    P = lambda t: (c[0] + r * math.cos(t), c[1] - r * math.sin(t))
    b = [circle(c, r), arrow((15, c[1]), (320, c[1]), GREY, 1.5), arrow((c[0], 330), (c[0], 25), GREY, 1.5)]
    pts = [(math.pi / 6, "π/6", "(√3/2, 1/2)", GREEN), (math.pi / 4, "π/4", "(√2/2, √2/2)", ORANGE), (math.pi / 3, "π/3", "(1/2, √3/2)", BLUE)]
    for t, name, xy, col in pts:
        p = P(t)
        b += [line(c, p, col, 2), line(p, (p[0], c[1]), col, 1.5, "4 4"), dot(p, col),
              text(p[0] + 12, p[1] + 2, f"{name}: {xy}", 14, col, "start")]
    b += [dot(P(0)), dot(P(math.pi / 2)), dot(P(math.pi)), dot(P(-math.pi / 2)),
          text(302, 200, "0", 14), text(180, 42, "π/2", 14, INK, "start"), text(22, 172, "π", 14), text(172, 328, "3π/2", 14, INK, "start"),
          text(328, 170, "cos", 14, GREY, "start"), text(152, 30, "sin", 14, GREY, "end")]
    save("02-math-language/05-functions/06-trig-circle", "angles", 400, 345, b)


def sector():
    """2.5: triangle OAB inside the sector inside the triangle OAC."""
    o, r, t = (40, 250), 220, 0.8
    A, B, C = (o[0] + r, o[1]), (o[0] + r * math.cos(t), o[1] - r * math.sin(t)), (o[0] + r, o[1] - r * math.tan(t))
    b = [poly([o, A, C], PALE_ORANGE, ORANGE),
         f'<path d="M {o[0]} {o[1]} L {A[0]:.1f} {A[1]:.1f} A {r} {r} 0 0 0 {B[0]:.1f} {B[1]:.1f} Z" fill="{PALE_GREEN}" stroke="{GREEN}" stroke-width="3"/>',
         poly([o, A, B], PALE_BLUE, BLUE),
         line(B, (B[0], o[1]), BLUE, 1.5, "4 4"), dot(o), dot(A), dot(B), dot(C),
         text(o[0] - 16, o[1] + 6, "O", 16), text(A[0] + 6, A[1] + 22, "A", 16), text(B[0] - 14, B[1] - 10, "B", 16), text(C[0] + 16, C[1] + 6, "C", 16),
         text(B[0] - 8, 190, "sin x", 14, BLUE, "end"), text(A[0] + 10, 140, "tg x", 14, ORANGE, "start"), text(o[0] + 58, o[1] - 16, "x", 16, GREEN, weight="600"),
         f'<path d="M {o[0] + 42} {o[1]} A 42 42 0 0 0 {o[0] + 42 * math.cos(t):.1f} {o[1] - 42 * math.sin(t):.1f}" fill="none" stroke="{GREEN}" stroke-width="2.5"/>',
         text(165, 292, "треугольник ⊂ сектор ⊂ большой треугольник", 14)]
    save("02-math-language/05-functions/06-trig-circle", "sector", 340, 305, b)


def staircase():
    """2.6: two staircases 1 + 2 + ... + n make a rectangle n x (n + 1)."""
    n, u, x0, y0 = 5, 38, 70, 20
    b = []
    for col in range(n):
        for row in range(n + 1):
            mine = row >= n - col
            b.append(rect(x0 + col * u, y0 + row * u, u, u, "#93c5fd" if mine else "#fed7aa"))
    b += [text(x0 + (k + 0.5) * u, y0 + 6 * u + 20, str(k + 1), 15, BLUE) for k in range(n)]
    b += [text(x0 + (k + 0.5) * u, y0 + 0.5 * u + 5, str(n - k), 15, ORANGE) for k in range(n)]
    b += [text(x0 - 12, y0 + 3 * u + 5, "n + 1", 15, INK, "end"), text(165, y0 + 6 * u + 46, "n = 5: две лестницы дают 5 · 6 клеток", 14)]
    save("02-math-language/06-sums/04-progressions", "staircase", 330, 305, b)


# ---------------------------------------------------------------- section 3
def colourings():
    """3.2: dominoes on a chess colouring, 1 x 3 strips on a three-colour one."""
    u, b = 28, []
    def board(x0, colour):
        return [rect(x0 + j * u, 15 + i * u, u, u, colour(i, j), LIGHT) for i in range(6) for j in range(6)]
    def strip(x0, i, j, w, h):
        return f'<rect x="{x0 + j * u + 4}" y="{15 + i * u + 4}" width="{w * u - 8}" height="{h * u - 8}" rx="8" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
    b += board(15, lambda i, j: "#cbd5e1" if (i + j) % 2 else "#ffffff")
    b += [strip(15, 0, 1, 2, 1), strip(15, 2, 0, 1, 2), strip(15, 3, 3, 2, 1), strip(15, 1, 5, 1, 2)]
    b += board(215, lambda i, j: ["#ffffff", "#bfdbfe", "#bbf7d0"][(i + j) % 3])
    b += [strip(215, 0, 1, 3, 1), strip(215, 2, 0, 1, 3), strip(215, 4, 2, 3, 1), strip(215, 1, 5, 1, 3)]
    b += [text(99, 205, "доминошка: два цвета", 14), text(299, 205, "полоска 1 × 3: три цвета", 14)]
    save("03-olympiad-ideas/02-invariants/04-colouring", "boards", 400, 220, b)


def positions():
    """3.5: positions 0..8 of the game «take 1, 2 or 3», moves out of 4 and into 4."""
    X, y, r, b = lambda k: 28 + k * 43, 95, 16, []
    for k in (1, 2, 3):
        b.append(curve((X(4) - 6, y - 17), ((X(4) + X(k)) / 2, y - 30 - 22 * (4 - k)), (X(k) + 5, y - 18), GREY))
    for k in (5, 6, 7):
        b.append(curve((X(k) - 6, y + 17), ((X(4) + X(k)) / 2, y + 22 + 24 * (k - 4)), (X(4) + 19 - 6 * (k - 4), y + 10 + 4 * (k - 4)), BLUE))
    for k in range(9):
        lose = k % 4 == 0
        b += [dot((X(k), y), ORANGE if lose else BLUE, r), text(X(k), y + 5, "П" if lose else "В", 15, "#ffffff", weight="600"),
              text(X(k) - (14 if k == 4 else 0), y - 22 if k not in (1, 2, 3, 4) else y + 34, str(k), 14, GREY)]
    b += [text(200, 185, "из 4 все ходы ведут в В; из 5, 6, 7 есть ход в 4", 14)]
    save("03-olympiad-ideas/05-games/02-positions", "line", 400, 200, b)


def balls():
    """3.1: two balls of radius 1 with a common subset C."""
    A, B, C = (130, 105), (250, 105), (190, 105)
    b = [circle(A, 82, BLUE, 2.5, BLUE, 0.1), circle(B, 82, ORANGE, 2.5, ORANGE, 0.1), line(A, C, BLUE, 2, "5 4"), line(C, B, ORANGE, 2, "5 4"),
         dot(A, BLUE, 7), dot(B, ORANGE, 7), dot(C, INK, 7), text(A[0], 90, "A", 17, BLUE), text(B[0], 90, "B", 17, ORANGE), text(C[0], 90, "C", 17),
         text(148, 126, "≤ 1", 14, BLUE), text(233, 126, "≤ 1", 14, ORANGE), text(190, 215, "C в обоих шарах, поэтому d(A, B) ≤ 1 + 1", 14)]
    save("03-olympiad-ideas/01-pigeonhole/12-worked-hamming", "balls", 380, 230, b)


# ---------------------------------------------------------------- section 8
def planes():
    """8.1: three planes seen edge-on."""
    b, cap = [], [("общая прямая", "бесконечно много"), ("две параллельны", "решений нет"), ("призма", "решений нет")]
    cols = (BLUE, ORANGE, GREEN)
    for k in range(3):
        cx = 75 + k * 148
        if k == 0:
            for t, c in zip((0.3, 1.35, 2.4), cols):
                b.append(line((cx - 52 * math.cos(t), 75 + 52 * math.sin(t)), (cx + 52 * math.cos(t), 75 - 52 * math.sin(t)), c))
            b.append(dot((cx, 75), INK, 6))
        if k == 1:
            b += [line((cx - 52, 50), (cx + 52, 50), BLUE), line((cx - 52, 100), (cx + 52, 100), ORANGE), line((cx - 25, 125), (cx + 25, 25), GREEN)]
        if k == 2:
            b += [line((cx - 55, 105), (cx + 55, 105), BLUE), line((cx - 48, 125), (cx + 14, 22), ORANGE), line((cx + 48, 125), (cx - 14, 22), GREEN)]
        b += [text(cx, 155, cap[k][0], 14, INK, weight="600"), text(cx, 175, cap[k][1], 14, GREY)]
    save("08-linear-algebra-1/01-gauss/08-planes", "edge-on", 446, 190, b)


def transforms():
    """8.2: what the three matrices of the table do to the unit square."""
    b = []
    items = [("было", (1, 0), (0, 1)), ("растяжение", (2, 0), (0, 1)), ("сдвиг", (1, 0), (1, 1)), ("поворот", (0, 1), (-1, 0))]
    for k, (name, p, q) in enumerate(items):
        ox, oy, u = 72 + (k % 2) * 180, 105 + (k // 2) * 165, 46
        S = lambda v: (ox + v[0] * u, oy - v[1] * u)
        b += [line((ox - 60, oy), (ox + 108, oy), LIGHT, 1.5), line((ox, oy + 18), (ox, oy - 75), LIGHT, 1.5)]
        b += [poly([S((0, 0)), S(p), S((p[0] + q[0], p[1] + q[1])), S(q)], PALE_BLUE, EDGE, 1.5)]
        b += [arrow(S((0, 0)), S(p), BLUE), arrow(S((0, 0)), S(q), ORANGE)]
        b += [text(ox + 22, oy + 38, name, 15, INK, weight="600")]
        lab = lambda v, s, c: text(S(v)[0] + (12 if v[0] >= 0 else -14), S(v)[1] + (18 if v[1] == 0 else -6), s, 14, c)
        b += [lab(p, "e₁" if k == 0 else "Ae₁", BLUE), lab(q, "e₂" if k == 0 else "Ae₂", ORANGE)]
    save("08-linear-algebra-1/02-matrices/02-product", "plane", 380, 320, b)


def sarrus():
    """8.3: the two triples of diagonals of the rule of Sarrus."""
    b, u, v = [], 34, 40
    for k, (cap, c) in enumerate((("с плюсом", BLUE), ("с минусом", ORANGE))):
        X, Y = lambda j: 25 + k * 200 + j * u, lambda i: 35 + i * v
        for s in range(3):
            a, z = ((s, 0), (s + 2, 2)) if k == 0 else ((s + 2, 0), (s, 2))
            b.append(f'<line x1="{X(a[0])}" y1="{Y(0)}" x2="{X(z[0])}" y2="{Y(2)}" stroke="{PALE_BLUE if k == 0 else PALE_ORANGE}" stroke-width="24" stroke-linecap="round"/>')
        for i in range(3):
            for j in range(5):
                b += [text(X(j), Y(i) + 5, f"a{'₁₂₃'[i]}{'₁₂₃'[j % 3]}", 15, INK if j < 3 else GREY)]
        b += [line((X(2) + u / 2, Y(0) - 18), (X(2) + u / 2, Y(2) + 18), LIGHT, 2), text(X(2), Y(2) + 46, cap, 15, c, weight="600")]
    save("08-linear-algebra-1/03-determinant/04-definition", "sarrus", 390, 175, b)


def kernel():
    """8.7: the plane x1 + x2 + x3 = 0 goes to zero, the rest of the space to a line."""
    o, z = (95, 105), (315, 105)
    b = [poly([(15, 125), (95, 65), (175, 85), (95, 145)], PALE_ORANGE, ORANGE, 2), arrow(o, (118, 22), BLUE), dot(o, INK, 5),
         text(48, 128, "Ker A", 15, ORANGE), text(130, 34, "(1, 1, 1)", 14, BLUE, "start"),
         arrow((195, 105), (245, 105), INK, 2), text(220, 92, "A", 17),
         line((265, 105), (365, 105), LIGHT, 1.5), line((315, 160), (315, 40), LIGHT, 1.5), line((268, 152), (366, 54), BLUE), dot(z, ORANGE, 7),
         text(358, 48, "Im A", 15, BLUE, "end"), text(326, 124, "0", 15, ORANGE),
         text(95, 185, "вход: 3 измерения", 14), text(315, 185, "выход", 14), text(195, 212, "плоскость ушла в ноль, осталась прямая: 2 + 1 = 3", 14, GREY)]
    save("08-linear-algebra-1/07-rank/04-kernel-image", "collapse", 390, 225, b)


# ---------------------------------------------------------------- section 11
def bases():
    """11.1: one vector, coordinates (4, 3) in the old basis and (1, 2) in the new one."""
    b, u = [], 31
    for k in (0, 1):
        ox, oy = 25 + k * 200, 165
        S = lambda x, y: (ox + x * u, oy - y * u)
        e, f = ((1, 0), (0, 1)) if k == 0 else ((2, 1), (1, 1))
        if k == 0:
            b += [line(S(i, 0), S(i, 4), LIGHT, 1.5) for i in range(6)] + [line(S(0, i), S(5, i), LIGHT, 1.5) for i in range(5)]
            b += [line(S(4, 0), S(4, 3), GREY, 1.5, "4 4"), line(S(0, 3), S(4, 3), GREY, 1.5, "4 4")]
        else:
            b += [arrow(S(1, 1), S(2, 2), ORANGE, 3), line(S(2, 2), S(4, 3), GREY, 1.5, "4 4"), line(S(2, 1), S(4, 3), GREY, 1.5, "4 4")]
        b += [arrow(S(0, 0), S(4, 3), INK, 3), arrow(S(0, 0), S(*e), BLUE), arrow(S(0, 0), S(*f), ORANGE)]
        b += [text(S(4, 3)[0] + 10, S(4, 3)[1] - 4, "v", 16)]
        if k == 0:
            b += [text(ox + 16, oy + 18, "e₁", 15, BLUE), text(ox - 13, oy - 18, "e₂", 15, ORANGE), text(ox + 75, 205, "v = 4e₁ + 3e₂", 15)]
        else:
            b += [text(S(2, 1)[0] + 14, S(2, 1)[1] + 12, "e₁′", 15, BLUE), text(S(1, 1)[0] - 14, S(1, 1)[1] - 6, "e₂′", 15, ORANGE), text(ox + 75, 205, "v = 1 · e₁′ + 2e₂′", 15)]
    save("11-linear-algebra-2/01-linear-maps/08-change-basis", "two-bases", 400, 222, b)


def projector():
    """11.5: v = (3, 1) = (8, -4) + (-5, 5) for P = (2 2; -1 -1)."""
    u, o = 22, (150, 135)
    S = lambda x, y: (o[0] + x * u, o[1] - y * u)
    b = [line((10, o[1]), (375, o[1]), LIGHT, 1.5), line((o[0], 10), (o[0], 245), LIGHT, 1.5),
         line(S(-5, 2.5), S(9.6, -4.8), PALE_BLUE, 7), line(S(-5.6, 5.6), S(4.8, -4.8), PALE_ORANGE, 7),
         line(S(3, 1), S(8, -4), ORANGE, 1.5, "5 4"), line(S(3, 1), S(-5, 5), BLUE, 1.5, "5 4"),
         arrow(S(0, 0), S(8, -4), BLUE), arrow(S(0, 0), S(-5, 5), ORANGE), arrow(S(0, 0), S(3, 1), INK), dot(o, INK, 5),
         text(S(3, 1)[0] + 8, S(3, 1)[1] - 6, "v = (3, 1)", 15, INK, "start"), text(S(8, -4)[0] - 4, S(8, -4)[1] - 14, "Pv", 16, BLUE, "start"),
         text(S(-5, 5)[0] + 14, S(-5, 5)[1] + 4, "v − Pv", 16, ORANGE, "start"),
         text(12, 100, "Im P", 15, BLUE, "start"), text(S(4.6, -4.8)[0] + 4, S(4.6, -4.8)[1] + 14, "Ker P", 15, ORANGE, "start")]
    save("11-linear-algebra-2/05-cayley-hamilton-projectors/12-involutions-projectors", "split", 385, 260, b)


def chains():
    """11.6: the operator A - lambda E moves along two chains, blocks of size 3 and 2."""
    b, X = [], lambda k: 45 + k * 90
    for y, names, cap in ((55, ["e₃", "e₂", "e₁", "0"], "клетка 3 × 3"), (125, ["f₂", "f₁", "0"], "клетка 2 × 2")):
        s = 4 - len(names)
        for i, nm in enumerate(names):
            k = i + s
            if i < len(names) - 1:
                b.append(arrow((X(k) + 20, y), (X(k + 1) - 20, y), GREY, 2.5))
            c = "#ffffff" if nm == "0" else (ORANGE if i == len(names) - 2 else BLUE)
            b += [circle((X(k), y), 18, EDGE if nm == "0" else c, 2, c), text(X(k), y + 5, nm, 15, INK if nm == "0" else "#ffffff", weight="600")]
        b.append(text(X(3) + 28, y + 5, cap, 14, INK, "start"))
    b += [text(90, 32, "A − λE", 14, GREY), text(210, 172, "оранжевым: собственные векторы, по одному на клетку", 14)]
    save("11-linear-algebra-2/06-jordan-form-cyclic/02-jordan-block", "chains", 430, 188, b)


# ---------------------------------------------------------------- section 5
def pt(c, r, deg):
    """Point at a clock angle: degrees clockwise from the top."""
    a = math.radians(deg)
    return (c[0] + r * math.sin(a), c[1] - r * math.cos(a))


def arc(c, r, a1, a2, col, w=5):
    """Clockwise arc from a1 to a2."""
    p, q, large = pt(c, r, a1), pt(c, r, a2), 1 if (a2 - a1) % 360 > 180 else 0
    return f'<path d="M {p[0]:.1f} {p[1]:.1f} A {r} {r} 0 {large} 1 {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


# Bayes tree
b=[]; root=(30,130)
for i,(y,ph,pa,prod) in enumerate([(40,'0,5','0,01','0,005'),(130,'0,3','0,02','0,006'),(220,'0,2','0,05','0,010')]):
    mid=(170,y); end=(300,y)
    b+= [line(root,mid), line(mid,end,ORANGE), dot(mid,BLUE,8), dot(end,ORANGE,8),
         text(98,{40:75,130:122,220:196}[y],ph,14), text(235,y-8,pa,14,ORANGE),
         text(170,y-16 if i<2 else y+24,f'поставщик {i+1}',13,BLUE), text(316,y+5,f'брак: {prod}',14,INK,"start")]
b+=[dot(root,INK,8), text(215,270,'по пути вероятности перемножаются, по путям складываются',13,GREY)]
save('05-discrete-probability/02-conditional-probability/04-bayes', 'tree', 430, 280, b)

# first point + two arcs
b=[]; c,r=(105,120),75
b+=[circle(c,r), arc(c,r,300,120,BLUE), line(pt(c,r,300),pt(c,r,120),GREY,1.5,'5 4')]
for n,a in enumerate([300,335,20,60,95],1):
    b+=[dot(pt(c,r,a),BLUE if n==1 else INK), text(*[pt(c,r+17,a)[0], pt(c,r+17,a)[1]+5],str(n),14)]
b.append(text(105,240,'точка 1 «первая»',14))
c=(325,120)
b+=[circle(c,r), arc(c,r,320,100,BLUE), arc(c,r,100,320,ORANGE), dot(pt(c,r,320)), dot(pt(c,r,100))]
for s,a in (('i',320),('j',100)):
    p=pt(c,r+17,a); b.append(text(p[0],p[1]+5,s,16))
b+=[text(325,240,'две дуги дают весь круг',14), text(338,95,'от i до j',13,BLUE), text(315,160,'от j до i',13,ORANGE)]
save('05-discrete-probability/03-symmetry/04-anchor-point', 'arcs', 430, 255, b)

# three diameters
ang={'a':300,'b':0,'c':50}; ang.update({k+'′':(v+180)%360 for k,v in list(ang.items())})
def panel(cx,tri,cap):
    c,r=(cx,120),75; o=[circle(c,r)]
    for k in 'abc': o.append(line(pt(c,r,ang[k]),pt(c,r,ang[k+'′']),EDGE,1.5,'5 4'))
    P=' '.join(f'{pt(c,r,ang[k])[0]:.1f},{pt(c,r,ang[k])[1]:.1f}' for k in tri)
    o.append(f'<polygon points="{P}" fill="{BLUE}" fill-opacity="0.15" stroke="{BLUE}" stroke-width="3"/>')
    for k,a in ang.items():
        o.append(dot(pt(c,r,a),BLUE if k in tri else GREY,5)); p=pt(c,r+17,a); o.append(text(p[0],p[1]+5,k,16))
    o+=[dot(c,ORANGE,5), text(cx,240,cap,14)]
    return o
save('05-discrete-probability/03-symmetry/10-worked-triangle', 'diameters', 430, 255, panel(105,['a','b','c'],'a, b, c: центр снаружи')+panel(325,['a','b′','c'],'a, b′, c: центр внутри'))

# reflection
path=[2,1,2,1,0,1,0,1,2]; t0=path.index(0)
X=lambda t:50+t*42; Y=lambda v:110-v*35
b=[line((X(0),Y(0)),(X(8)+15,Y(0)),INK,1.5), line((X(0),Y(3)),(X(0),Y(-3)),INK,1.5)]
for v in (-2,-1,1,2): b.append(line((X(0),Y(v)),(X(8),Y(v)),"#e5e7eb",1))
for v in (-2,0,2): b.append(text(X(0)-14,Y(v)+5,str(v).replace('-','−'),14))
for t in range(t0): b+=[line((X(t),Y(-path[t])),(X(t+1),Y(-path[t+1])),ORANGE,3,'6 4')]
for t in range(8): b.append(line((X(t),Y(path[t])),(X(t+1),Y(path[t+1])),BLUE,3))
b+=[dot((X(0),Y(2)),BLUE), dot((X(0),Y(-2)),ORANGE), dot((X(8),Y(2)),BLUE), dot((X(t0),Y(0)),INK,7),
    text(X(t0)+8,Y(0)+22,'первый ноль',13,INK,'start'), text(X(2.5),Y(2)-14,'путь из a',13,BLUE), text(X(2.5),Y(-2)+22,'отражённый кусок из −a',13,ORANGE), text(X(8),Y(2)-14,'b',15)]
save('05-discrete-probability/08-random-walks-markov/04-reflection', 'path', 410, 230, b)

for draw in (maps, windmill, unit_circle, sector, staircase, colourings, positions, balls, planes, transforms, sarrus, kernel, bases, projector, chains):
    draw()
