"""Lightweight, themeable SVG illustrations.

Photographs are used for physical products (commodities, produce, inputs).
Weather, telemetry and analytics use these hand-built vectors instead: a few
hundred bytes each, crisp at any size, and colour-matched to the bio-emerald
design tokens. Everything is inline so there are no extra requests and no
external icon library to keep in sync.
"""

from __future__ import annotations

_ATTRS = (
    'xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" fill="none" '
    'role="presentation" aria-hidden="true" focusable="false"'
)


def _wrap(name: str, body: str) -> str:
    return f'<svg class="ag-illu ag-illu-{name}" {_ATTRS}>{body}</svg>'


def sun() -> str:
    rays = "".join(
        f'<path d="M48 {y1}V{y2}"/>'
        for y1, y2 in ((8, 17), (79, 88))
    ) + "".join(
        f'<path d="M{x1} 48H{x2}"/>'
        for x1, x2 in ((8, 17), (79, 88))
    ) + "".join(
        f'<path d="M{x1} {y1}l6 6"/>'
        for x1, y1 in ((20, 20), (70, 20), (20, 70), (70, 70))
    )
    return _wrap(
        "sun",
        '<defs><radialGradient id="agSunFill" cx="38%" cy="34%" r="72%">'
        '<stop offset="0" stop-color="#fde68a"/><stop offset="1" stop-color="#f59e0b"/>'
        "</radialGradient></defs>"
        f'<g class="ag-illu-rays" stroke="#f59e0b" stroke-width="4.5" '
        f'stroke-linecap="round">{rays}</g>'
        '<circle cx="48" cy="48" r="21" fill="url(#agSunFill)"/>'
        '<circle cx="41" cy="41" r="6" fill="#fffbeb" opacity=".55"/>',
    )


def humidity() -> str:
    return _wrap(
        "humidity",
        '<defs><linearGradient id="agDropFill" x1="30" y1="14" x2="66" y2="84" '
        'gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#7dd3fc"/><stop offset="1" stop-color="#0284c7"/>'
        "</linearGradient></defs>"
        '<path d="M48 9C48 9 24 37 24 55a24 24 0 0048 0C72 37 48 9 48 9Z" '
        'fill="url(#agDropFill)"/>'
        '<path d="M37 55a11 11 0 0010 11" stroke="#e0f2fe" stroke-width="4" '
        'stroke-linecap="round" opacity=".75"/>'
        '<circle cx="58" cy="45" r="4" fill="#e0f2fe" opacity=".55"/>',
    )


def rain() -> str:
    return _wrap(
        "rain",
        '<defs><linearGradient id="agCloudFill" x1="26" y1="24" x2="70" y2="60" '
        'gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#f0f9ff"/><stop offset="1" stop-color="#bae6fd"/>'
        "</linearGradient></defs>"
        '<path d="M29 55a14 14 0 011-27.9A19 19 0 0167 33a12.5 12.5 0 011 25H29Z" '
        'fill="url(#agCloudFill)" stroke="#7dd3fc" stroke-width="2.5" '
        'stroke-linejoin="round"/>'
        '<g class="ag-illu-drops" stroke="#0ea5e9" stroke-width="4.5" stroke-linecap="round">'
        '<path d="M35 63l-2.5 9" style="animation-delay:0s"/>'
        '<path d="M49 63l-2.5 9" style="animation-delay:.35s"/>'
        '<path d="M63 63l-2.5 9" style="animation-delay:.7s"/>'
        "</g>",
    )


def wind() -> str:
    return _wrap(
        "wind",
        '<g stroke="#15803d" stroke-width="4.5" stroke-linecap="round" fill="none">'
        '<path d="M12 34h40a9 9 0 10-9-9"/>'
        '<path d="M12 50h52a8 8 0 11-8 8"/>'
        '<path d="M12 66h30"/>'
        "</g>"
        '<path d="M72 24c8 1 12 6 13 12-6-1-11-4-13-12Z" fill="#86efac"/>'
        '<path d="M78 60c6 2 9 6 9 11-5-1-8-4-9-11Z" fill="#4ade80"/>',
    )


def analytics() -> str:
    return _wrap(
        "analytics",
        '<defs><linearGradient id="agBarFill" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#4ade80"/><stop offset="1" stop-color="#15803d"/>'
        "</linearGradient></defs>"
        '<path d="M14 82h68" stroke="#bbf7d0" stroke-width="3" stroke-linecap="round"/>'
        '<rect x="20" y="54" width="12" height="24" rx="4" fill="url(#agBarFill)" opacity=".65"/>'
        '<rect x="42" y="42" width="12" height="36" rx="4" fill="url(#agBarFill)" opacity=".8"/>'
        '<rect x="64" y="28" width="12" height="50" rx="4" fill="url(#agBarFill)"/>'
        '<path d="M18 44l20-12 18 6 22-22" stroke="#f59e0b" stroke-width="4" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M78 16h10v10" stroke="#f59e0b" stroke-width="4" '
        'stroke-linecap="round" stroke-linejoin="round"/>',
    )


def ai() -> str:
    return _wrap(
        "ai",
        '<defs><radialGradient id="agAiFill" cx="36%" cy="32%" r="74%">'
        '<stop offset="0" stop-color="#d9f99d"/><stop offset=".45" stop-color="#4ade80"/>'
        '<stop offset="1" stop-color="#15803d"/></radialGradient></defs>'
        '<circle cx="48" cy="48" r="25" fill="url(#agAiFill)"/>'
        '<circle cx="48" cy="48" r="34" stroke="#86efac" stroke-width="2.5" '
        'stroke-dasharray="5 8" opacity=".8"/>'
        '<path d="M48 14v6M48 76v6M14 48h6M76 48h6" stroke="#22c55e" '
        'stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M63 30l2.2 5.8L71 38l-5.8 2.2L63 46l-2.2-5.8L55 38l5.8-2.2Z" '
        'fill="#fef9c3"/>'
        '<circle cx="37" cy="57" r="4.5" fill="#ecfdf5" opacity=".85"/>',
    )


def leaf() -> str:
    return _wrap(
        "leaf",
        '<defs><linearGradient id="agLeafFill" x1="20" y1="18" x2="74" y2="78" '
        'gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#86efac"/><stop offset="1" stop-color="#15803d"/>'
        "</linearGradient></defs>"
        '<path d="M48 80C32 66 24 52 27 37c3-14 15-22 30-21 8 0 15 3 18 5-1 16-5 31-15 42-6 7-12 12-12 17Z" '
        'fill="url(#agLeafFill)"/>'
        '<path d="M47 78c-2-20 4-35 17-48" stroke="#ecfdf5" stroke-width="3.5" '
        'stroke-linecap="round" opacity=".7"/>',
    )


_ILLUSTRATIONS = {
    "sun": sun,
    "temp": sun,
    "temperature": sun,
    "humidity": humidity,
    "droplet": humidity,
    "rain": rain,
    "rainfall": rain,
    "wind": wind,
    "analytics": analytics,
    "chart": analytics,
    "ai": ai,
    "leaf": leaf,
}


def illustration(name: str) -> str:
    """Return an inline SVG for ``name`` (falls back to a leaf)."""
    return _ILLUSTRATIONS.get(str(name or "").lower(), leaf)()
