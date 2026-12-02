"""Hand-drawn SVG artwork for the UI: kolam, gopuram, lamp, and navagraha badges.

Everything is generated here as plain SVG (no image files, no CDN), so it
scales, follows the palette in theme.py, and ships with the code.
"""

from __future__ import annotations

import math

from tamil_josiyam.ui.theme import GOLD, MAROON, PAPER, PEACOCK, PEACOCK_DEEP


def kolam_svg(size: int = 120, color: str = GOLD, dot: str = MAROON) -> str:
    """A pulli (dot) kolam: centre dot, two rings of dots, petals and loops."""
    c = size / 2
    r1, r2 = size * 0.2, size * 0.38
    parts = [
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" '
        f'fill="none" stroke="{color}" stroke-width="{max(1.2, size / 90):.2f}" stroke-linecap="round">'
    ]
    for k in range(8):
        a = math.radians(k * 45)
        x1, y1 = c + r1 * math.cos(a), c + r1 * math.sin(a)
        # petal (lens) from centre to the inner-ring dot
        nx, ny = -math.sin(a) * r1 * 0.32, math.cos(a) * r1 * 0.32
        mx, my = (c + x1) / 2, (c + y1) / 2
        parts.append(
            f'<path d="M{c:.1f} {c:.1f} Q{mx + nx:.1f} {my + ny:.1f} {x1:.1f} {y1:.1f} '
            f'Q{mx - nx:.1f} {my - ny:.1f} {c:.1f} {c:.1f}Z"/>'
        )
        parts.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{size * 0.045:.1f}"/>')
        # teardrop loop reaching out to the outer ring
        b = math.radians(k * 45 + 22.5)
        x2, y2 = c + r2 * math.cos(b), c + r2 * math.sin(b)
        bx, by = c + r1 * 1.05 * math.cos(b), c + r1 * 1.05 * math.sin(b)
        px, py = -math.sin(b) * size * 0.07, math.cos(b) * size * 0.07
        parts.append(
            f'<path d="M{bx:.1f} {by:.1f} C{x2 + px:.1f} {y2 + py:.1f} {x2 - px + (x2 - c) * 0.25:.1f} '
            f'{y2 - py + (y2 - c) * 0.25:.1f} {bx:.1f} {by:.1f}Z" opacity="0.85"/>'
        )
        parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{size * 0.017:.1f}" fill="{dot}" stroke="none"/>')
    parts.append(f'<circle cx="{c:.1f}" cy="{c:.1f}" r="{size * 0.42:.1f}" stroke-dasharray="1 {size / 30:.1f}" opacity="0.7"/>')
    parts.append(f'<circle cx="{c:.1f}" cy="{c:.1f}" r="{size * 0.03:.1f}" fill="{dot}" stroke="none"/>')
    parts.append("</svg>")
    return "".join(parts)


def gopuram_svg(width: int = 300, color: str = GOLD) -> str:
    """Line drawing of a temple tower (gopuram): stacked tiers, barrel roof, kalasams."""
    h = width * 0.62
    parts = [
        f'<svg width="{width}" height="{h:.0f}" viewBox="0 0 300 186" aria-hidden="true" fill="none" '
        f'stroke="{color}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">'
    ]
    base_y, tier_h, half = 186.0, 22.0, 92.0
    for i in range(5):
        y0 = base_y - i * tier_h
        y1 = y0 - tier_h
        w0 = half - i * 12
        w1 = w0 - 8
        parts.append(f'<path d="M{150 - w0} {y0} L{150 - w1} {y1} L{150 + w1} {y1} L{150 + w0} {y0}"/>')
        parts.append(f'<path d="M{150 - w1 + 2} {y1 + 4} H{150 + w1 - 2}" opacity="0.6"/>')
        # niches with tiny figures
        n = 5 - i // 2
        for j in range(n):
            x = 150 - w1 + (j + 0.5) * (2 * w1) / n
            parts.append(f'<path d="M{x - 4:.1f} {y0 - 3} V{y1 + 9} Q{x:.1f} {y1 + 5} {x + 4:.1f} {y1 + 9} V{y0 - 3}"/>')
    top = base_y - 5 * tier_h
    parts.append(f'<path d="M100 {top} Q100 {top - 26} 150 {top - 28} Q200 {top - 26} 200 {top}"/>')
    parts.append(f'<path d="M92 {top} H208"/>')
    for x in (118, 134, 150, 166, 182):
        parts.append(
            f'<path d="M{x} {top - 27} v-4 M{x - 4} {top - 31} q4 -9 8 0 M{x} {top - 40} v-5"/>'
        )
    parts.append(f'<path d="M60 186 V176 H240 V186" opacity="0.7"/>')
    parts.append(f'<path d="M135 186 V160 Q150 146 165 160 V186" />')
    parts.append("</svg>")
    return "".join(parts)


def lamp_svg(size: int = 96) -> str:
    """Kuthuvilakku (brass oil lamp) used on empty states."""
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 96 96" aria-hidden="true" fill="none" '
        f'stroke="{GOLD}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        f'<path d="M48 6c5 6 5 11 0 16-5-5-5-10 0-16Z" fill="#f6c453" stroke="{MAROON}" stroke-width="1.4"/>'
        '<path d="M28 30c6 6 34 6 40 0"/>'
        '<path d="M24 28h48"/>'
        '<path d="M22 28c2-3 6-3 8 0M66 28c2-3 6-3 8 0"/>'
        '<path d="M44 36h8M46 36v34M50 36v34"/>'
        '<circle cx="48" cy="50" r="4"/>'
        '<path d="M38 72h20l4 6H34Z"/>'
        '<path d="M28 84h40l-4-6"/>'
        '<path d="M26 90h44"/>'
        "</svg>"
    )


# Traditional navagraha colors (softened to sit on white).
PLANET_COLORS = {
    "Sun": "#c2410c", "Moon": "#5b7083", "Mars": "#b42318", "Mercury": "#2f7a4b",
    "Jupiter": "#b7860b", "Venus": "#b83280", "Saturn": "#26408b", "Rahu": "#4b5563", "Ketu": "#7c4a1e",
}

_PLANET_PATHS = {
    "Sun": '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="1.6" fill="currentColor"/>',
    "Moon": '<path d="M15.5 4.5a7.5 7.5 0 1 0 4 12.2A6 6 0 0 1 15.5 4.5Z"/>',
    "Mars": '<circle cx="10" cy="14" r="5"/><path d="M13.6 10.4 19 5M14.5 5H19v4.5"/>',
    "Mercury": '<circle cx="12" cy="11" r="4"/><path d="M8.5 3.5a4 3 0 0 0 7 0M12 15v6M9 18.5h6"/>',
    "Jupiter": '<path d="M6 7.5c2.5-3 6.5-2 6 1.5-.4 3-4 5.5-6 8h12M15.5 4v16"/>',
    "Venus": '<circle cx="12" cy="9" r="5"/><path d="M12 14v7M9 18h6"/>',
    "Saturn": '<path d="M7 4h6M10 2.5v13c0-3 2-5 4.5-5s3.5 2 2.5 4.5-2.5 3.5-.5 5.5"/>',
    "Rahu": '<path d="M7 17v-6a5 5 0 0 1 10 0v6"/><circle cx="7" cy="18.5" r="1.8"/><circle cx="17" cy="18.5" r="1.8"/>',
    "Ketu": '<path d="M7 7v6a5 5 0 0 0 10 0V7"/><circle cx="7" cy="5.5" r="1.8"/><circle cx="17" cy="5.5" r="1.8"/>',
}


def planet_badge(planet: str, size: int = 44) -> str:
    """Round badge with the planet's classical symbol in its navagraha color."""
    color = PLANET_COLORS.get(planet, PEACOCK)
    inner = _PLANET_PATHS.get(planet, '<circle cx="12" cy="12" r="6"/>')
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 44 44" aria-hidden="true" style="flex:0 0 {size}px">'
        f'<circle cx="22" cy="22" r="21" fill="{color}" opacity="0.12"/>'
        f'<circle cx="22" cy="22" r="20" fill="none" stroke="{color}" stroke-width="1.2"/>'
        f'<g transform="translate(10 10)" fill="none" stroke="{color}" color="{color}" stroke-width="1.8" '
        f'stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>'
    )


def app_mark_svg(size: int = 128) -> str:
    """Standalone logo used to render the favicon PNG."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 64 64">'
        f'<circle cx="32" cy="32" r="30" fill="{PEACOCK_DEEP}" stroke="{GOLD}" stroke-width="3"/>'
        f'<g fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round">'
        '<path d="M32 11c6 7 6 14 0 21-6-7-6-14 0-21Z"/><path d="M32 53c6-7 6-14 0-21-6 7-6 14 0 21Z"/>'
        '<path d="M11 32c7-6 14-6 21 0-7 6-14 6-21 0Z"/><path d="M53 32c-7-6-14-6-21 0 7 6 14 6 21 0Z"/></g>'
        f'<circle cx="32" cy="32" r="3.4" fill="{PAPER}"/></svg>'
    )
