"""Generate the figure of course lesson 0.1: which topics past ШАД entrance problems touch.

Run from the repo root: python3 figures/intro-0-1.py
It writes figures/intro-0-1-topics.svg. Standard library only.

The counts are the "total" column of the level-1 topic table in the course repo
(docs/research/analysis.md, section 2): unique counted problems, a hybrid problem counts in each
of its topics, so the shares add up to more than 100%. The denominator 367 is the number of unique
counted problems there. Change the table, change COUNTS and TOTAL here.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent
TOTAL = 367
# (label, count, covered by the course). Algorithms are a separate course, hence the grey bar.
COUNTS = [
    ("Линейная алгебра", 98, True),
    ("Теория вероятностей", 89, True),
    ("Алгоритмы", 64, False),
    ("Комбинаторика", 52, True),
    ("Интегралы", 33, True),
    ("Пределы и последовательности", 29, True),
    ("Ряды", 24, True),
]

INK = "#111827"
MUTED = "#6b7280"
GRID = "#e5e7eb"
BAR = "#2563eb"
BAR_OFF = "#9ca3af"

LABEL_W = 250
BAR_MAX = 330
ROW = 40
BAR_H = 22
TOP = 20
LEFT = 20


def bar_path(x, y, w, h, r=4):
    """Bar anchored at the baseline on the left, rounded only at the data end."""
    return (
        f"M{x},{y} H{x + w - r} Q{x + w},{y} {x + w},{y + r} "
        f"V{y + h - r} Q{x + w},{y + h} {x + w - r},{y + h} H{x} Z"
    )


def topics():
    shares = [(label, round(100 * n / TOTAL), on) for label, n, on in COUNTS]
    top = max(s for _, s, _ in shares)
    scale = BAR_MAX / top
    w = LEFT + LABEL_W + BAR_MAX + 150
    h = TOP + ROW * len(shares) + 24
    x0 = LEFT + LABEL_W
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
    ]
    for pct in (10, 20):
        gx = x0 + pct * scale
        out.append(f'<line x1="{gx:.1f}" y1="{TOP - 6}" x2="{gx:.1f}" y2="{TOP + ROW * len(shares) - 10}" stroke="{GRID}"/>')
        out.append(
            f'<text x="{gx:.1f}" y="{TOP + ROW * len(shares) + 8}" text-anchor="middle" font-size="12" '
            f'fill="{MUTED}">{pct}%</text>'
        )
    for i, (label, share, on) in enumerate(shares):
        y = TOP + i * ROW
        bw = share * scale
        out.append(
            f'<text x="{x0 - 12}" y="{y + BAR_H / 2 + 5}" text-anchor="end" font-size="15" fill="{INK}">{label}</text>'
        )
        out.append(f'<path d="{bar_path(x0, y, bw, BAR_H)}" fill="{BAR if on else BAR_OFF}"/>')
        note = f"{share}%" if on else f"{share}% · в отдельном курсе"
        out.append(
            f'<text x="{x0 + bw + 8:.1f}" y="{y + BAR_H / 2 + 5}" font-size="14" '
            f'font-weight="{600 if on else 400}" fill="{INK if on else MUTED}">{note}</text>'
        )
    out.append(f'<line x1="{x0}" y1="{TOP - 6}" x2="{x0}" y2="{TOP + ROW * len(shares) - 10}" stroke="{MUTED}"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (OUT / "intro-0-1-topics.svg").write_text(topics(), encoding="utf-8")
