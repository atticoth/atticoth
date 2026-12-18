"""Shared visual kit for ATTICO.SYS // NEXUS (standard library only)."""
import json
import os
import re
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
with open(os.path.join(ROOT, "scripts", "icons.json"), encoding="utf-8") as f:
    ICONS = json.load(f)  # Simple Icons (CC0)

BLACK, GRAPHITE, CYAN, VIOLET = "#07060F", "#111827", "#00D9FF", "#8B5CF6"
LILAC, WHITE, PINK = "#A970FF", "#E6EDF3", "#FF2E9A"
DIM, LINE = "#94A3B8", "#263349"
DESKTOP, MOBILE = 880, 440

# Angular lettering drawn as strokes, so it never depends on an installed font.
GLYPHS = {
    "A": (100, "M0 129.5V30L30 0H100V129.5M0 76H100"),
    "C": (100, "M109.5 0H30L0 30V120H109.5"),
    "E": (100, "M109.5 0H0V120H109.5M0 60H90"),
    "I": (0, "M0 -9.5V129.5"),
    "N": (100, "M0 129.5V0H70L100 30V129.5"),
    "O": (100, "M50 0H100V90L70 120H0V30L30 0H51"),
    "S": (100, "M109.5 0H30L0 30V60H100V90L70 120H-9.5"),
    "T": (100, "M-9.5 0H109.5M50 0V129.5"),
    "U": (100, "M0 -9.5V90L30 120H100V-9.5"),
    "X": (100, "M0 -9.5V20L100 100V129.5M100 -9.5V20L0 100V129.5"),
    "Y": (100, "M0 -9.5V28L50 62L100 28V-9.5M50 62V129.5"),
    ".": (0, "M0 110.5V129.5"),
    "/": (50, "M60 -9.5L-10 129.5"),
    " ": (10, ""),
}


def lettering(text, x, y, scale, color, css=""):
    """Return (svg, width) for text drawn with GLYPHS."""
    out, cx = "", 9.5
    for i, ch in enumerate(text):
        w, d = GLYPHS[ch]
        if d:
            out += (f'<path class="{css}" style="animation-delay:{i * .09:.2f}s" pathLength="100" '
                    f'transform="translate({cx:g} 0)" d="{d}"/>')
        cx += w + 38
    return (f'<g transform="translate({x:g} {y:g}) scale({scale:g})" fill="none" stroke="{color}" '
            f'stroke-width="19">{out}</g>', (cx - 28.5) * scale)


def text(x, y, s, size=16, color=WHITE, bold=False, anchor="start", extra=""):
    width = len(s) * size * .6
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    weight = ' font-weight="700"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" textLength="{width:.1f}" '
            f'fill="{color}"{weight} {extra}>{escape(s)}</text>')


def wrap(s, limit):
    lines, cur = [], ""
    for word in s.split():
        if cur and len(cur) + 1 + len(word) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur]


def icon(name, x, y, size, color):
    return (f'<path transform="translate({x:.1f} {y:.1f}) scale({size / 24:.3f})" '
            f'fill="{color}" d="{ICONS[name]}"/>')


def box(x, y, w, h, cut=12, fill=GRAPHITE, stroke=LINE, extra=""):
    d = (f"M{x:.1f} {y:.1f}H{x + w - cut:.1f}L{x + w:.1f} {y + cut:.1f}V{y + h:.1f}"
         f"H{x + cut:.1f}L{x:.1f} {y + h - cut:.1f}Z")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" {extra}/>'


def trace(d, color=CYAN, delay=0.0, dur=4.0):
    """A circuit line with one pulse of data travelling along it."""
    return (f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
            f'<path class="pulse" style="animation-delay:{delay:g}s;animation-duration:{dur:g}s" '
            f'pathLength="100" d="{d}" fill="none" stroke="{color}" stroke-width="2"/>')


def cursor(x, y, size, color=CYAN):
    return (f'<rect class="cursor" x="{x:.1f}" y="{y - size * .82:.1f}" width="{size * .55:.1f}" '
            f'height="{size:.1f}" fill="{color}"/>')


def section(width, number, title):
    """Section heading; content starts at y = top(width)."""
    m = margin(width)
    y = top(width) - 38 if width == MOBILE else top(width) - 24
    label = f"// {title}"
    end = m + 34 + len(label) * 10.8 + 18
    return (text(m, y, number, 20, CYAN, True) + text(m + 34, y, label, 18, WHITE, True)
            + f'<path d="M{end:.0f} {y - 6}H{width - m}" stroke="{LINE}" stroke-width="1.5"/>'
            + f'<path d="M{width - m - 36} {y - 6}H{width - m}" stroke="{VIOLET}" stroke-width="3"/>')


def top(width):
    return 62 if width == DESKTOP else 84


def margin(width):
    return 28 if width == DESKTOP else 16


CSS = """
text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}
.cursor{animation:blink 1.2s steps(1) infinite}
.pulse{stroke-dasharray:8 120;stroke-dashoffset:8;stroke-linecap:round;animation:flow 4s linear infinite}
.led{animation:led 4s ease-in-out infinite}
@keyframes blink{50%{opacity:0}}
@keyframes flow{to{stroke-dashoffset:-100}}
@keyframes led{0%,60%,100%{opacity:.45}25%{opacity:1}}
"""


def save(name, width, height, label, body, css=""):
    height = round(height)
    frame = box(1, 1, width - 2, height - 2, 18, BLACK, "url(#edge)", 'stroke-width="1.5"')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(label)}">
<style>{CSS}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="edge" x2="1" y2="1"><stop stop-color="{CYAN}" stop-opacity=".65"/><stop offset=".35" stop-color="{LINE}"/><stop offset=".7" stop-color="{LINE}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".8"/></linearGradient></defs>
{frame}
{body}
</svg>
'''
    svg = re.sub(r'(\.\d)0+(?=[" ])', r"\1", svg)
    suffix = "" if width == DESKTOP else "-mobile"
    with open(os.path.join(ASSETS, f"{name}{suffix}.svg"), "w", encoding="utf-8") as out:
        out.write(svg)
