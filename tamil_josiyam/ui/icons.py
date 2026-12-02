"""Line icons for the UI.

Geometry follows the Lucide icon set (ISC License, https://lucide.dev. Copyright Lucide Contributors). Strokes are recolored to this app's terracotta
palette. No emoji. Icons are inlined so the app does not fetch a CDN at runtime.
"""

from __future__ import annotations

from tamil_josiyam.ui.theme import BRAND, GOLD, PAPER_RAISED

# Lucide-style 24×24 outlines (ISC). Keys are stable names used by the app.
_PATHS: dict[str, str] = {
    "sun": (
        '<circle cx="12" cy="12" r="4"/>'
        '<path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>'
    ),
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "coins": (
        '<circle cx="8" cy="8" r="6"/><path d="M18.09 10.37A6 6 0 1 1 10.34 18"/>'
        '<path d="M7 6h1v4"/><path d="m16.71 13.88.7.71-2.82 2.82"/>'
    ),
    "briefcase": (
        '<rect width="20" height="14" x="2" y="7" rx="2" ry="2"/>'
        '<path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>'
    ),
    "plane": (
        '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5'
        'c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>'
    ),
    "star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    "calendar": (
        '<path d="M8 2v4M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/>'
        '<path d="M3 10h18"/>'
    ),
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "grid": (
        '<rect width="7" height="7" x="3" y="3" rx="1"/>'
        '<rect width="7" height="7" x="14" y="3" rx="1"/>'
        '<rect width="7" height="7" x="14" y="14" rx="1"/>'
        '<rect width="7" height="7" x="3" y="14" rx="1"/>'
    ),
    "hourglass": '<path d="M5 22h14M5 2h14M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12 7.586 16.414A2 2 0 0 0 7 17.828V22M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "compare": '<circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M13 6h3a2 2 0 0 1 2 2v7M11 18H8a2 2 0 0 1-2-2V9"/>',
    "orbit": (
        '<circle cx="12" cy="12" r="3"/>'
        '<circle cx="19" cy="5" r="2"/>'
        '<circle cx="5" cy="19" r="2"/>'
        '<path d="M10.4 21.9a10 10 0 0 0 9.5-13.5M3.1 10.4a10 10 0 0 1 15.5-5"/>'
    ),
    "bird": '<path d="M16 7h.01M3.4 18A10.85 10.85 0 0 1 2 12a10 10 0 0 1 16-7.7A10 10 0 1 1 6 19.3M12 20a4 4 0 0 0 4-4"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    "type": '<polyline points="4 7 4 4 20 4 20 7"/><line x1="9" x2="15" y1="20" y2="20"/><line x1="12" x2="12" y1="4" y2="20"/>',
    "landmark": '<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
    "book": '<path d="M12 7v14M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    "hash": '<line x1="4" x2="20" y1="9" y2="9"/><line x1="4" x2="20" y1="15" y2="15"/><line x1="10" x2="8" y1="3" y2="21"/><line x1="16" x2="14" y1="3" y2="21"/>',
    "scale": '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1ZM2 16l3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1ZM7 21h10M12 3v18M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
    "message": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "map-pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "home": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "users": (
        '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/>'
        '<circle cx="9" cy="7" r="4"/>'
        '<path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>'
    ),
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 12.57-8.58 3.91a2 2 0 0 1-1.66 0L3.18 12.57"/><path d="m22 17.57-8.58 3.91a2 2 0 0 1-1.66 0L3.18 17.57"/>',
    "bar-chart": '<line x1="12" x2="12" y1="20" y2="10"/><line x1="18" x2="18" y1="20" y2="4"/><line x1="6" x2="6" y1="20" y2="14"/>',
    "link": '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
    "globe": (
        '<circle cx="12" cy="12" r="10"/>'
        '<path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20M2 12h20"/>'
    ),
    # Original 24×24 marks drawn for this palette (not Lucide).
    "si-chart": (
        '<rect width="18" height="18" x="3" y="3" rx="1.5"/>'
        '<path d="M3 9h18M3 15h18M9 3v18M15 3v18"/>'
        f'<rect width="6" height="6" x="9" y="9" fill="{PAPER_RAISED}" stroke="{BRAND}"/>'
    ),
    "kolam": (
        f'<circle cx="12" cy="12" r="9"/>'
        f'<circle cx="12" cy="12" r="6" stroke="{GOLD}"/>'
        '<path d="M12 4.5c1.2 2.4 2.4 3.2 0 7.2-2.4-4-1.2-4.8 0-7.2Z"/>'
        '<path d="M12 4.5c1.2 2.4 2.4 3.2 0 7.2-2.4-4-1.2-4.8 0-7.2Z" transform="rotate(90 12 12)"/>'
        '<path d="M12 4.5c1.2 2.4 2.4 3.2 0 7.2-2.4-4-1.2-4.8 0-7.2Z" transform="rotate(180 12 12)"/>'
        '<path d="M12 4.5c1.2 2.4 2.4 3.2 0 7.2-2.4-4-1.2-4.8 0-7.2Z" transform="rotate(270 12 12)"/>'
        f'<circle cx="12" cy="12" r="1.7" fill="{BRAND}" stroke="none"/>'
    ),
    "wheel": (
        '<circle cx="12" cy="12" r="9"/>'
        '<circle cx="12" cy="12" r="3.2"/>'
        '<path d="M12 3v5.8M12 15.2V21M3 12h5.8M15.2 12H21"/>'
        '<path d="M6.1 6.1 10 10M14 14l3.9 3.9M6.1 17.9 10 14M14 10l3.9-3.9"/>'
        f'<path d="M8 13.2c.6-1.6 2-2.5 4-2.5" stroke="{GOLD}"/>'
    ),
}


def icon(name: str, size: int = 18, color: str | None = None) -> str:
    """Inline SVG. Unknown names fall back to the info mark."""
    inner = _PATHS.get(name) or _PATHS["info"]
    stroke = color or BRAND
    return (
        f'<svg class="ui-icon" width="{size}" height="{size}" viewBox="0 0 24 24" '
        f'fill="none" stroke="{stroke}" stroke-width="1.75" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{inner}</svg>'
    )


def icon_chip(name: str, label: str) -> str:
    return (
        f'<span class="icon-chip">{icon(name, 16, BRAND)}'
        f'<span>{label}</span></span>'
    )


def icon_rail(items: list[tuple[str, str]]) -> str:
    chips = "".join(icon_chip(n, lab) for n, lab in items)
    return f'<div class="icon-rail">{chips}</div>'


def section_head(name: str, title: str) -> str:
    return (
        f'<div class="section-head">'
        f'<span class="icon-tile">{icon(name, 20, GOLD)}</span>'
        f"<h3>{title}</h3></div>"
    )


def empty_block(message: str) -> str:
    return (
        f'<div class="empty-hint">'
        f'<div class="empty-icon">{icon("kolam", 28, BRAND)}</div>'
        f"<p>{message}</p></div>"
    )
