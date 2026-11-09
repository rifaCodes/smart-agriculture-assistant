"""Themed Altair charts for the dashboard.

Altair ships with Streamlit, so no extra dependency is required.
"""

import altair as alt
import pandas as pd

CROP_COLORS = ["#16a34a", "#f59e0b", "#7c3aed", "#0ea5e9"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def _market_frame() -> pd.DataFrame:
    series = {
        "Paddy": [1120, 1130, 1125, 1140, 1145, 1150, 1160],
        "Potato": [1440, 1430, 1425, 1410, 1405, 1400, 1395],
        "Onion": [2700, 2750, 2800, 2820, 2860, 2880, 2900],
        "Maize": [1230, 1235, 1240, 1242, 1245, 1248, 1250],
    }
    rows = [
        {"Day": day, "Crop": crop, "Price": value}
        for crop, values in series.items()
        for day, value in zip(DAYS, values)
    ]
    return pd.DataFrame(rows)


def market_trend_chart() -> alt.Chart:
    """A soft gradient area chart of seven-day crop prices (BDT/quintal)."""
    frame = _market_frame()
    base = alt.Chart(frame).encode(
        x=alt.X(
            "Day:N",
            sort=DAYS,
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
                symbolType="circle",
                symbolSize=80,
                labelFont="Plus Jakarta Sans",
                labelFontSize=11,
                labelColor="#5b6b62",
            ),
        ),
        tooltip=[
            alt.Tooltip("Crop:N", title="Crop"),
            alt.Tooltip("Day:N", title="Day"),
            alt.Tooltip("Price:Q", title="BDT/quintal", format=",.0f"),
        ],
    )
    area = base.mark_area(
        interpolate="monotone",
        opacity=0.16,
        line={"strokeWidth": 2.6},
    )
    return (
        area.properties(height=285)
        .configure_view(strokeOpacity=0)
        .configure_axis(
            gridColor="#eef4ec",
            labelColor="#5b6b62",
            labelFont="Plus Jakarta Sans",
            labelFontSize=11,
            titleColor="#5b6b62",
            titleFont="Plus Jakarta Sans",
        )
    )
