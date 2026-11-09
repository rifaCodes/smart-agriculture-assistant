"""Themed Altair charts for the dashboard with bilingual support."""

import altair as alt
import pandas as pd

CROP_COLORS = ["#16a34a", "#f59e0b", "#7c3aed", "#0ea5e9"]

DAYS_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAYS_BN = ["সোম", "মঙ্গল", "বুধ", "বৃহস্পতি", "শুক্র", "শনি", "রবি"]

SERIES_DATA = {
    "Paddy": [1120, 1130, 1125, 1140, 1145, 1150, 1160],
    "Potato": [1440, 1430, 1425, 1410, 1405, 1400, 1395],
    "Onion": [2700, 2750, 2800, 2820, 2860, 2880, 2900],
    "Maize": [1230, 1235, 1240, 1242, 1245, 1248, 1250],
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
    """A soft gradient area chart of seven-day crop prices (BDT/quintal)."""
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
                title=None, grid=True, domain=False, ticks=False, format=",.0f"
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

    area = base.mark_area(opacity=0.18, interpolate="monotone")
    line = base.mark_line(strokeWidth=2.6, interpolate="monotone")
    points = base.mark_point(size=36, filled=True)

    chart = (
        (area + line + points)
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
