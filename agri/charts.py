"""Themed Altair charts for the dashboard with bilingual support."""

import altair as alt
import pandas as pd

CROP_COLORS = ["#16a34a", "#f59e0b", "#7c3aed", "#0ea5e9"]

DAYS_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAYS_BN = ["সোম", "মঙ্গল", "বুধ", "বৃহস্পতি", "শুক্র", "শনি", "রবি"]

# Per-kg BDT (quintal = 100 kg; original per-quintal sample / 100).
SERIES_DATA = {
    "Paddy": [11.2, 11.3, 11.25, 11.4, 11.45, 11.5, 11.6],
    "Potato": [14.4, 14.3, 14.25, 14.1, 14.05, 14.0, 13.95],
    "Onion": [27.0, 27.5, 28.0, 28.2, 28.6, 28.8, 29.0],
    "Maize": [12.3, 12.35, 12.4, 12.42, 12.45, 12.48, 12.5],
}

CROP_LABELS = {
    "bn": {
        "Paddy": "ধান (Paddy)",
        "Potato": "আলু (Potato)",
        "Onion": "পেঁয়াজ (Onion)",
        "Maize": "ভুট্টা (Maize)",
    },
    "en": {
        "Paddy": "Paddy rice",
        "Potato": "Potato",
        "Onion": "Red onion",
        "Maize": "Yellow maize",
    },
}


def _market_frame(lang: str = "bn") -> pd.DataFrame:
    days = DAYS_BN if lang == "bn" else DAYS_EN
    crop_map = CROP_LABELS.get(lang, CROP_LABELS["bn"])

    rows = [
        {"Day": day, "Crop": crop_map.get(crop, crop), "Price": value}
        for crop, values in SERIES_DATA.items()
        for day, value in zip(days, values)
    ]
    return pd.DataFrame(rows)


def market_trend_chart(lang: str = "bn") -> alt.Chart:
    """A soft gradient area chart of seven-day crop prices (BDT/kg)."""
    frame = _market_frame(lang)
    days = DAYS_BN if lang == "bn" else DAYS_EN

    base = alt.Chart(frame).encode(
        x=alt.X(
            "Day:N",
            sort=days,
            axis=alt.Axis(
                labelAngle=0, title=None, labelPadding=8, domain=False, ticks=False
            ),
        ),
        y=alt.Y(
            "Price:Q",
            axis=alt.Axis(
                title=None, grid=True, domain=False, ticks=False, format=",.2f"
            ),
        ),
        color=alt.Color(
            "Crop:N",
            scale=alt.Scale(range=CROP_COLORS),
            legend=alt.Legend(
                title=None,
                orient="top",
                direction="horizontal",
                labelFontSize=12,
                symbolSize=110,
                padding=10,
            ),
        ),
    )

    # NOTE: keep a single `mark_line` layer. Layering `mark_area` + `mark_line`
    # + `mark_point` on shared encodings makes the Vega renderer emit
    # `Infinity` / `-MAX_VALUE` SVG transforms (`translate(...,Infinity)`,
    # `<path d>` bad number) in Streamlit 1.50 — a rendering bug, not bad data.
    line = base.mark_line(strokeWidth=2.6, interpolate="monotone")

    chart = (
        line
        .properties(height=290)
        .configure_view(strokeWidth=0)
        .configure_axis(
            labelFont="Plus Jakarta Sans, sans-serif",
            labelColor="#5b6b62",
            gridColor="#e8f0e6",
            gridDash=[3, 3],
        )
    )
    return chart
