#!/usr/bin/env python3
"""Shared SVG drawing primitives for Echo M3 Phase 3 visuals.

Inherits Phase 2 visual-style-tokens.json:
「温润纸感·极简细线插画风」
"""

from html import escape
import math
import unicodedata

# Phase 2 verified tokens
TOKENS = {
    "bg": "#FAF7F2",
    "bg_warm": "#F3EDE2",
    "card_bg": "#FFFFFF",
    "shadow": "#E8E0D2",
    "ink": "#1E293B",
    "ink_soft": "#475569",
    "ink_muted": "#64748B",
    "border": "#E2E8F0",
    "border_strong": "#CBD5E1",
    "gold": "#D97706",
    "gold_bright": "#F59E0B",
    "gold_bg": "#FEF3C7",
    "indigo": "#2563EB",
    "indigo_bg": "#DBEAFE",
    "indigo_soft": "#EFF6FF",
    "teal": "#0D9488",
    "teal_bg": "#CCFBF1",
    "teal_soft": "#F0FDFA",
    "coral": "#DC2626",
    "coral_bg": "#FEE2E2",
    "coral_soft": "#FEF2F2",
    "purple": "#7C3AED",
    "purple_bg": "#EDE9FE",
    "purple_soft": "#F5F3FF",
    "font_serif": "Noto Serif CJK SC, Georgia, serif",
    "font_sans": "Noto Sans CJK SC, system-ui, sans-serif",
    "font_mono": "Noto Sans Mono CJK SC, monospace",
}


def char_visual_width(ch: str) -> float:
    """Estimate character width in em units for CJK + Latin mixed text."""
    ea = unicodedata.east_asian_width(ch)
    if ea in ("W", "F"):
        return 1.0
    if ch in " ilI1.,:;|!'`":
        return 0.34
    if ch in "mwMW@":
        return 0.78
    return 0.56


def wrap_text(text: str, max_width_px: float, font_size: float) -> list[str]:
    """Wrap CJK/Latin mixed text to fit max_width_px."""
    lines: list[str] = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        cur = ""
        cur_w = 0.0
        for ch in para:
            w = char_visual_width(ch) * font_size
            if cur and cur_w + w > max_width_px:
                lines.append(cur.rstrip())
                cur = ch.lstrip() if ch == " " else ch
                cur_w = char_visual_width(cur) * font_size if cur else 0.0
            else:
                cur += ch
                cur_w += w
        if cur:
            lines.append(cur.rstrip())
    return lines


def text_el(
    x: float,
    y: float,
    text: str,
    size: float = 15,
    fill: str | None = None,
    weight: str = "400",
    font: str = "sans",
    anchor: str = "start",
    opacity: float = 1.0,
) -> str:
    fill = fill or TOKENS["ink"]
    ff = TOKENS[f"font_{font}"]
    op = f' opacity="{opacity}"' if opacity < 1.0 else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{ff}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{op}>'
        f"{escape(text)}</text>"
    )


def wrapped_text(
    x: float,
    y: float,
    text: str,
    max_w: float,
    size: float = 14,
    line_h: float | None = None,
    fill: str | None = None,
    weight: str = "400",
    font: str = "sans",
    anchor: str = "start",
    max_lines: int | None = None,
) -> tuple[str, int]:
    """Render wrapped text and return (svg_string, num_lines)."""
    line_h = line_h or (size * 1.48)
    lines = wrap_text(text, max_w, size)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        if len(lines[-1]) > 2:
            lines[-1] = lines[-1][:-1] + "…"
    fill = fill or TOKENS["ink"]
    ff = TOKENS[f"font_{font}"]
    parts = [
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{ff}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">'
    ]
    for idx, line in enumerate(lines):
        dy = 0 if idx == 0 else line_h
        parts.append(f'<tspan x="{x:.1f}" dy="{dy:.1f}">{escape(line)}</tspan>')
    parts.append("</text>")
    return "".join(parts), len(lines)


def card(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = "#FFFFFF",
    stroke: str | None = None,
    stroke_w: float = 1.5,
    rx: float = 12,
    shadow: bool = True,
    dash: str | None = None,
) -> str:
    stroke = stroke or TOKENS["border_strong"]
    out = []
    if shadow:
        out.append(
            f'<rect x="{x + 3:.1f}" y="{y + 4:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{rx}" fill="{TOKENS["shadow"]}" opacity="0.65" />'
        )
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"{dash_attr} />'
    )
    return "\n".join(out)


def pill(
    x: float,
    y: float,
    text: str,
    bg: str,
    fg: str,
    size: float = 12,
    px: float = 10,
    h: float = 24,
    weight: str = "600",
    stroke: str | None = None,
    font: str = "sans",
) -> tuple[str, float]:
    """Draw a rounded pill badge and return (svg, width)."""
    tw = sum(char_visual_width(c) for c in text) * size
    w = tw + px * 2
    st = f' stroke="{stroke}" stroke-width="1"' if stroke else ""
    s = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" '
        f'fill="{bg}"{st} />'
        + text_el(
            x + w / 2,
            y + h / 2 + size * 0.36,
            text,
            size=size,
            fill=fg,
            weight=weight,
            font=font,
            anchor="middle",
        )
    )
    return s, w


def echo_logo(cx: float, cy: float, scale: float = 0.72) -> str:
    """Exact Echo logo from Phase 2 assets/echo-logo.svg."""
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.3f})">
  <circle cx="0" cy="0" r="29" fill="#FFFFFF" stroke="#1E293B" stroke-width="2.2" />
  <path d="M -7 -13 A 14 14 0 0 0 -7 13" fill="none" stroke="#2563EB" stroke-width="3.4" stroke-linecap="round" />
  <path d="M -14 -19 A 21 21 0 0 0 -14 19" fill="none" stroke="#2563EB" stroke-width="2.2" stroke-linecap="round" opacity="0.65" />
  <circle cx="0" cy="0" r="4.8" fill="#D97706" stroke="#1E293B" stroke-width="1.5" />
  <path d="M 7 -13 A 14 14 0 0 1 7 13" fill="none" stroke="#0D9488" stroke-width="3.4" stroke-linecap="round" />
  <path d="M 14 -19 A 21 21 0 0 1 14 19" fill="none" stroke="#0D9488" stroke-width="2.2" stroke-linecap="round" opacity="0.65" />
</g>"""


def svg_defs() -> str:
    """Shared dot grid pattern and arrow markers."""
    return f"""<defs>
  <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="12" cy="12" r="1.15" fill="#DDD5C7" />
  </pattern>
  <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['ink']}" />
  </marker>
  <marker id="arr-indigo" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['indigo']}" />
  </marker>
  <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['teal']}" />
  </marker>
  <marker id="arr-purple" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['purple']}" />
  </marker>
  <marker id="arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['coral']}" />
  </marker>
  <marker id="arr-gold" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{TOKENS['gold']}" />
  </marker>
</defs>"""


def page_chrome(
    w: int,
    h: int,
    badge: str,
    title: str,
    subtitle: str,
    footer_left: str,
    footer_right: str = "Echo｜深度内容思考与共鸣社区 · M3 Phase 3",
    badge_bg: str | None = None,
    badge_fg: str | None = None,
) -> tuple[str, str]:
    """Return (header_svg, footer_svg) for consistent visual identity."""
    badge_bg = badge_bg or TOKENS["gold_bg"]
    badge_fg = badge_fg or TOKENS["gold"]
    b_svg, bw = pill(108, 28, badge, badge_bg, badge_fg, size=12, px=11, h=24, font="mono")
    header = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{svg_defs()}
<rect width="{w}" height="{h}" fill="{TOKENS['bg']}" />
<rect width="{w}" height="{h}" fill="url(#dotGrid)" />
<rect x="0" y="0" width="{w}" height="106" fill="{TOKENS['bg_warm']}" opacity="0.82" />
<line x1="0" y1="106" x2="{w}" y2="106" stroke="{TOKENS['border_strong']}" stroke-width="1.5" />
{echo_logo(62, 54, 0.78)}
{b_svg}
{text_el(108 + bw + 14, 46, "Echo · 客户旅程与关键交互场景视觉化", size=13, fill=TOKENS['ink_muted'], weight="500")}
{text_el(108, 84, title, size=29, fill=TOKENS['ink'], weight="700", font="serif")}
{text_el(w - 44, 82, subtitle, size=14, fill=TOKENS['ink_soft'], weight="400", anchor="end")}
"""
    fy = h - 44
    footer = f"""
<rect x="0" y="{fy}" width="{w}" height="44" fill="{TOKENS['bg_warm']}" opacity="0.92" />
<line x1="0" y1="{fy}" x2="{w}" y2="{fy}" stroke="{TOKENS['border_strong']}" stroke-width="1.2" />
{text_el(44, fy + 27, footer_left, size=12.5, fill=TOKENS['ink_muted'], weight="400")}
{text_el(w - 44, fy + 27, footer_right, size=12.5, fill=TOKENS['ink_muted'], weight="500", anchor="end", font="mono")}
</svg>"""
    return header, footer


def phone_frame(
    x: float,
    y: float,
    w: float,
    h: float,
    step_label: str,
    step_title: str,
    accent: str,
    accent_bg: str,
    app_bar: str = "Echo",
) -> str:
    """Draw a clean minimalist phone wireframe container with step header above."""
    p_svg, pw = pill(x, y, step_label, accent_bg, accent, size=12, px=10, h=24, font="mono")
    phone_y = y + 36
    phone_h = h - 36
    return f"""{p_svg}
{text_el(x + pw + 10, y + 17, step_title, size=16, fill=TOKENS['ink'], weight="700")}
<rect x="{x + 4:.1f}" y="{phone_y + 5:.1f}" width="{w:.1f}" height="{phone_h:.1f}" rx="24" fill="{TOKENS['shadow']}" opacity="0.7" />
<rect x="{x:.1f}" y="{phone_y:.1f}" width="{w:.1f}" height="{phone_h:.1f}" rx="24" fill="#FFFFFF" stroke="{TOKENS['ink']}" stroke-width="2" />
<rect x="{x + 8:.1f}" y="{phone_y + 8:.1f}" width="{w - 16:.1f}" height="32" rx="14" fill="{TOKENS['bg_warm']}" />
<circle cx="{x + 26:.1f}" cy="{phone_y + 24:.1f}" r="3.5" fill="{accent}" />
{text_el(x + 38, phone_y + 29, app_bar, size=12.5, fill=TOKENS['ink_soft'], weight="600", font="mono")}
{text_el(x + w - 22, phone_y + 29, "08:24", size=11.5, fill=TOKENS['ink_muted'], anchor="end", font="mono")}
<line x1="{x + 8:.1f}" y1="{phone_y + 42:.1f}" x2="{x + w - 8:.1f}" y2="{phone_y + 42:.1f}" stroke="{TOKENS['border']}" stroke-width="1" />
"""


def icon_lock(cx: float, cy: float, color: str = "#2563EB", scale: float = 1.0) -> str:
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <rect x="-6" y="-1" width="12" height="9" rx="2" fill="{color}" fill-opacity="0.12" />
  <path d="M -3.5 -1 V -4.5 A 3.5 3.5 0 0 1 3.5 -4.5 V -1" />
</g>"""


def icon_warning(cx: float, cy: float, color: str = "#DC2626", scale: float = 1.0) -> str:
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M 0 -8 L 8 7 L -8 7 Z" fill="{color}" fill-opacity="0.12" />
  <line x1="0" y1="-2.5" x2="0" y2="2" />
  <circle cx="0" cy="4.6" r="0.9" fill="{color}" stroke="none" />
</g>"""


def icon_search(cx: float, cy: float, color: str = "#475569", scale: float = 1.0) -> str:
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round">
  <circle cx="-1.5" cy="-1.5" r="5.5" />
  <line x1="2.8" y1="2.8" x2="7.5" y2="7.5" />
</g>"""


def icon_bookmark(cx: float, cy: float, color: str = "#0D9488", scale: float = 1.0) -> str:
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})" fill="{color}" fill-opacity="0.15" stroke="{color}" stroke-width="1.8" stroke-linejoin="round">
  <path d="M -5 -7 H 5 V 7 L 0 3.5 L -5 7 Z" />
</g>"""


def icon_share(cx: float, cy: float, color: str = "#7C3AED", scale: float = 1.0) -> str:
    return f"""<g transform="translate({cx:.1f},{cy:.1f}) scale({scale:.2f})" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  <path d="M 0 5 V -6" />
  <path d="M -4 -2 L 0 -6 L 4 -2" />
  <path d="M -6 2 V 6 H 6 V 2" />
</g>"""
