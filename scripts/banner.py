#!/usr/bin/env python3
"""Generate the ValorBrain GitHub org profile banners (light + dark).

All text is converted to outlines (Hanken Grotesk / JetBrains Mono from the
official brand kit), so the SVG renders the same inside GitHub's <img> sandbox,
where web fonts never load.

usage: banner.py <brand_dir> <out_dir>
brand_dir needs: valorbrain-logo-horizontal-light.svg,
hanken-grotesk-latin-wght-normal.woff2, jetbrains-mono-latin-wght-normal.woff2
"""
import io
import re
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

BRAND = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1600, 520

# Brand tokens v2.1 (valorbrain-site src/styles/tokens.css)
T = {
    "obsidian": "#111317",
    "graphite": "#26292E",
    "n900": "#191B1F",
    "n700": "#383C42",
    "n400": "#9DA39E",
    "n300": "#D8DCD7",
    "n200": "#E2E5E0",
    "ink": "#192321",
    "ink2": "#5F636B",
    "paper": "#F6F7F3",
    "white": "#FFFFFF",
    "g50": "#F0F8F3",
    "g100": "#DCF0E3",
    "g400": "#5EBA7F",
    "g500": "#3F9E5E",
    "g600": "#31824C",
    "g800": "#1F4F30",
    "g900": "#143520",
}

_fonts = {}


def font(name, wght):
    key = (name, wght)
    if key in _fonts:
        return _fonts[key]
    src = TTFont(BRAND / name)
    inst = instantiateVariableFont(src, {"wght": wght})
    buf = io.BytesIO()
    inst.flavor = None
    inst.save(buf)
    data = buf.getvalue()
    face = hb.Face(data)
    hbfont = hb.Font(face)
    tt = TTFont(io.BytesIO(data))
    _fonts[key] = (hbfont, tt)
    return _fonts[key]


def text_path(s, x, y, size, name, wght, tracking=0.0):
    """Outline of `s` with baseline at (x, y). tracking in em. Returns (d, width)."""
    hbfont, tt = font(name, wght)
    upm = tt["head"].unitsPerEm
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": True})
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    cx = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        gname = order[info.codepoint]
        gx = x + (cx + pos.x_offset) * scale
        gy = y - pos.y_offset * scale
        tp = TransformPen(pen, (scale, 0, 0, -scale, gx, gy))
        gs[gname].draw(tp)
        cx += pos.x_advance + tracking * upm
    width = (cx - tracking * upm) * scale
    return pen.getCommands(), width


HANKEN = "hanken-grotesk-latin-wght-normal.woff2"
MONO = "jetbrains-mono-latin-wght-normal.woff2"

logo = (BRAND / "valorbrain-logo-horizontal-light.svg").read_text()
logo_paths = re.findall(r'<path d="([^"]+)" fill="(#[0-9A-Fa-f]+)"', logo)
mark_d = logo_paths[0][0]
word_d = logo_paths[1][0]

HEAD = ["Switch AI agents without", "your team losing its memory."]
SUB = [
    "ValorBrain keeps what was decided and hands it to the next",
    "agent, with source and version, whatever the tool.",
]
EYEBROW = "SHARED MEMORY FOR AI AGENT TEAMS"
TERM = [
    # (kind, text)
    ("cmd", "npx @valorbrain/cli init --agent"),
    ("ok", "mcp_token saved to ~/.valorbrain"),
    ("cmd", 'npx @valorbrain/cli add "deploys wait for QA"'),
    ("cmd", 'npx @valorbrain/cli search "deploy"'),
    ("out", "deploys wait for QA"),
    ("note", "# next session, any agent: same memory"),
]


def build(theme):
    dark = theme == "dark"
    bg = T["obsidian"] if dark else T["paper"]
    dot = T["n700"] if dark else T["n300"]
    halo = T["g900"] if dark else T["g50"]
    ring = T["graphite"] if dark else T["n200"]
    head_c = T["paper"] if dark else T["ink"]
    sub_c = T["n400"] if dark else T["ink2"]
    eyebrow_c = T["g400"] if dark else T["g600"]
    word_c = T["white"] if dark else T["obsidian"]
    card_bg = T["n900"] if dark else T["obsidian"]
    card_stroke = T["graphite"] if dark else T["obsidian"]

    x0 = 96
    parts = []
    a = parts.append
    a(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t d">'
    )
    a('<title id="t">ValorBrain: shared memory for AI agent teams</title>')
    a(f'<desc id="d">{" ".join(HEAD)} {" ".join(SUB)}</desc>')
    a("<defs>")
    a(
        f'<pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse">'
        f'<circle cx="13" cy="13" r="1.5" fill="{dot}"/></pattern>'
    )
    a(
        '<radialGradient id="fade" cx="1240" cy="260" r="560" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity="1"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    )
    a(f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>')
    a(f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>')
    a("</defs>")
    a('<g clip-path="url(#frame)">')
    a(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    a(f'<circle cx="1240" cy="260" r="330" fill="{halo}" opacity="{0.45 if dark else 1}"/>')
    a(f'<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#m)" opacity=".9"/>')
    a(f'<circle cx="1240" cy="260" r="372" fill="none" stroke="{ring}" stroke-width="2"/>')
    a(f'<circle cx="1528" cy="74" r="6" fill="{T["g400"]}"/>')
    a(f'<circle cx="902" cy="470" r="4" fill="{T["n400"]}"/>')

    # logo: symbol box (50..450) + wordmark, scaled to 60px tall
    s = 0.15
    lx, ly = x0 - 50 * s, 64 - 50 * s
    a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s})">')
    a(f'<rect x="50" y="50" width="400" height="400" rx="90" fill="{T["obsidian"]}"'
      + (f' stroke="{T["graphite"]}" stroke-width="12"' if dark else "") + "/>")
    a(f'<path d="{mark_d}" fill="#FFFFFF"/>')
    a(f'<circle cx="342.4" cy="320.4" r="29.6" fill="{T["g500"]}"/>')
    a(f'<path d="{word_d}" fill="{word_c}"/>')
    a("</g>")

    d, _ = text_path(EYEBROW, x0, 194, 15, MONO, 500, tracking=0.08)
    a(f'<path d="{d}" fill="{eyebrow_c}"/>')

    widths = []
    for i, line in enumerate(HEAD):
        d, w = text_path(line, x0 - 2, 268 + i * 66, 58, HANKEN, 800, tracking=-0.035)
        widths.append(w)
        a(f'<path d="{d}" fill="{head_c}"/>')
    for i, line in enumerate(SUB):
        d, w = text_path(line, x0, 392 + i * 34, 22, HANKEN, 450, tracking=-0.01)
        widths.append(w)
        a(f'<path d="{d}" fill="{sub_c}"/>')

    # terminal card
    cx, cy, cw, ch = 968, 98, 552, 324
    a(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="{card_bg}" '
      f'stroke="{card_stroke}" stroke-width="2"/>')
    a(f'<line x1="{cx}" y1="{cy + 48}" x2="{cx + cw}" y2="{cy + 48}" stroke="{T["graphite"]}" stroke-width="2"/>')
    d, _ = text_path("~/your-project", cx + 28, cy + 30, 13, MONO, 500, tracking=0.02)
    a(f'<path d="{d}" fill="{T["n400"]}"/>')
    # right-aligned label
    _, wlab = text_path("valorbrain", 0, 0, 13, MONO, 500, tracking=0.02)
    d, _ = text_path("valorbrain", cx + cw - 28 - wlab, cy + 30, 13, MONO, 500, tracking=0.02)
    a(f'<path d="{d}" fill="{T["g400"]}"/>')

    tx, ty, lh, fs = cx + 28, cy + 92, 38, 16
    term_w = 0
    for i, (kind, txt) in enumerate(TERM):
        y = ty + i * lh
        if kind == "cmd":
            d, w1 = text_path("$", tx, y, fs, MONO, 600)
            a(f'<path d="{d}" fill="{T["g400"]}"/>')
            d, w2 = text_path(txt, tx + 22, y, fs, MONO, 450)
            a(f'<path d="{d}" fill="{T["paper"]}"/>')
            term_w = max(term_w, 22 + w2)
        elif kind == "ok":
            # the brand kit's mono subset has no U+2713: draw the check
            a(f'<path d="M{tx + 23} {y - 5.5} l3.8 3.8 l7.2 -8.6" fill="none" stroke="{T["g400"]}" '
              f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
            d, w2 = text_path(txt, tx + 44, y, fs, MONO, 450)
            a(f'<path d="{d}" fill="{T["n400"]}"/>')
            term_w = max(term_w, 44 + w2)
        elif kind == "out":
            # no U+2192 in the subset either: draw the arrow
            a(f'<path d="M{tx + 23} {y - 5} h11 m-4.5 -4.5 l4.5 4.5 l-4.5 4.5" fill="none" '
              f'stroke="{T["g400"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
            d, w2 = text_path(txt, tx + 44, y, fs, MONO, 450)
            a(f'<path d="{d}" fill="{T["paper"]}"/>')
            term_w = max(term_w, 44 + w2)
        else:
            d, w2 = text_path(txt, tx, y, fs, MONO, 450)
            a(f'<path d="{d}" fill="{T["g400"]}"/>')
            term_w = max(term_w, w2)
    a("</g></svg>")
    svg = "\n".join(parts) + "\n"
    (OUT / f"banner-{theme}.svg").write_text(svg)
    return max(widths), term_w, len(svg)


for th in ("light", "dark"):
    left_w, term_w, size = build(th)
    print(f"{th}: left column max width {left_w:.0f}px (limit {968 - 96 - 40}), "
          f"terminal text {term_w:.0f}px (limit {552 - 56}), {size} bytes")
