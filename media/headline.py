#!/usr/bin/env python3
"""Draws the chart at the top of README.md: headline-light.svg and headline-dark.svg, in this folder.

New numbers: change them here, run `python3 media/headline.py`, and change the same numbers in README.md.
"""
from pathlib import Path

TITLE = "Qwen4-35B-A3B on two Arc Pro B70 cards"
SUBTITLE = "tokens per second, 150 W limit per card"
SERIES = [("4-bit", "KLD 0.0370"), ("8-bit", "KLD 0.0179")]
GROUPS = [("16 streams together", [1085, 844]), ("1 stream", [354, 282])]
FACTS = [
    ("55.7 s", ["to read 400K tokens", "Qwen4 8-bit, 2 cards,", "then 240 tok/s"]),
    ("1,390 tok/s", ["training Qwen3.8-27B", "all weights, BF16, 8 cards", "speed test, random tokens"]),
]

THEMES = {
    "light": dict(back="#ffffff", edge="#d1d9e0", text="#1f2328", soft="#59636e", bars=["#2f6fe8", "#9a4fd0"]),
    "dark": dict(back="#0d1117", edge="#3d444d", text="#f0f6fc", soft="#9198a1", bars=["#4d8dff", "#b266e6"]),
}
# On a phone the chart is 360 px wide, half of its own size: 24 is the smallest text that stays readable.
WIDTH, HEIGHT, LEFT, LONGEST_BAR, BAR = 720, 572, 28, 560, 34


def draw(theme):
    def text(x, y, words, size=24, color="text", weight=400):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{theme[color]}">{words}</text>'

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        'role="img" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', \'Noto Sans\', Helvetica, Arial, sans-serif">',
        f"<title>{TITLE}, {SUBTITLE}</title>",
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="14" fill="{theme["back"]}" stroke="{theme["edge"]}" stroke-width="2"/>',
        text(LEFT, 50, TITLE, size=31, weight=700),
        text(LEFT, 84, SUBTITLE, color="soft"),
    ]
    for i, (name, kld) in enumerate(SERIES):
        x = LEFT + i * 300
        out.append(f'<rect x="{x}" y="105" width="22" height="22" rx="4" fill="{theme["bars"][i]}"/>')
        out.append(text(x + 32, 124, f'<tspan font-weight="700">{name}</tspan>, {kld}'))
    longest = max(max(values) for _, values in GROUPS)
    y = 170
    for name, values in GROUPS:
        out.append(text(LEFT, y, name, weight=600))
        for i, value in enumerate(values):
            top, width = y + 12 + i * (BAR + 4), round(value / longest * LONGEST_BAR)
            out.append(f'<rect x="{LEFT}" y="{top}" width="{width}" height="{BAR}" rx="4" fill="{theme["bars"][i]}"/>')
            out.append(text(LEFT + width + 12, top + 27, f"{value:,}", size=30, weight=700))
        y += 122
    out.append(f'<path d="M{LEFT} 402H{WIDTH - LEFT}" stroke="{theme["edge"]}" stroke-width="2"/>')
    for i, (number, lines) in enumerate(FACTS):
        x = LEFT + i * 340
        out.append(text(x, 454, number, size=42, weight=700))
        out += [text(x, 488 + n * 30, line, color="soft" if n else "text") for n, line in enumerate(lines)]
    return "\n".join(out + ["</svg>", ""])


for name, theme in THEMES.items():
    (Path(__file__).parent / f"headline-{name}.svg").write_text(draw(theme))
