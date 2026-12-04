"""Themed Altair charts for the dashboard with bilingual support + ML forecast."""

import altair as alt
import pandas as pd

from .ml.forecaster import forecast_all_crops

CROP_COLORS = ["#16a34a", "#f59e0b", "#7c3aed", "#0ea5e9"]

DAYS_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAYS_BN = ["সোম", "মঙ্গল", "বুধ", "বৃহস্পতি", "শুক্র", "শনি", "রবি"]
FORECAST_DAYS_EN = ["+1d", "+2d", "+3d", "+4d", "+5d", "+6d", "+7d"]
FORECAST_DAYS_BN = ["+১ দিন", "+২ দিন", "+৩ দিন", "+৪ দিন", "+৫ দিন", "+৬ দিন", "+৭ দিন"]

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


def _market_frame(lang: str = "bn", include_forecast: bool = True) -> tuple[pd.DataFrame, list[str]]:
    days = DAYS_BN if lang == "bn" else DAYS_EN
    f_days = FORECAST_DAYS_BN if lang == "bn" else FORECAST_DAYS_EN
    crop_map = CROP_LABELS.get(lang, CROP_LABELS["bn"])
    obs_label = "পর্যবেক্ষিত" if lang == "bn" else "Observed"
    fc_label = "ML পূর্বাভাস" if lang == "bn" else "ML Forecast"

    rows = [
        {"Day": day, "Crop": crop_map.get(crop, crop), "Price": value, "Series": obs_label}
        for crop, values in SERIES_DATA.items()
        for day, value in zip(days, values)
    ]
    day_order = list(days)

    if include_forecast:
        forecasts = forecast_all_crops(SERIES_DATA, horizon=7)
        for crop, values in SERIES_DATA.items():
            label = crop_map.get(crop, crop)
            # Connect the last observed point seamlessly to the dashed forecast line
            rows.append({"Day": days[-1], "Crop": label, "Price": values[-1], "Series": fc_label})
            for f_day, f_val in zip(f_days, forecasts[crop]["forecast"]):
                rows.append({"Day": f_day, "Crop": label, "Price": f_val, "Series": fc_label})
        day_order.extend(f_days)

    return pd.DataFrame(rows), day_order


def market_forecast_summary(lang: str = "bn") -> list[dict]:
    """Return 7-day ML price forecast summaries for every crop."""
    forecasts = forecast_all_crops(SERIES_DATA, horizon=7)
    crop_map = CROP_LABELS.get(lang, CROP_LABELS["bn"])
    rows = []
    for crop, values in SERIES_DATA.items():
        fc = forecasts[crop]
        rows.append(
            {
                "crop_key": crop,
                "label": crop_map.get(crop, crop),
                "current": values[-1],
                "projected": fc["forecast"][-1],
                "delta_pct": fc["delta_pct"],
                "direction": fc["direction"],
            }
        )
    return rows


def market_trend_chart(lang: str = "bn", include_forecast: bool = True) -> alt.Chart:
    """Seven-day crop price trend + optional 7-day ML Ridge forecast (BDT/kg)."""
    frame, day_order = _market_frame(lang, include_forecast=include_forecast)
    obs_label = "পর্যবেক্ষিত" if lang == "bn" else "Observed"
    fc_label = "ML পূর্বাভাস" if lang == "bn" else "ML Forecast"

    base = alt.Chart(frame).encode(
        x=alt.X(
            "Day:N",
            sort=day_order,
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
        strokeDash=alt.StrokeDash(
            "Series:N",
            scale=alt.Scale(domain=[obs_label, fc_label], range=[[1, 0], [5, 4]]),
            legend=alt.Legend(title=None, orient="bottom", direction="horizontal")
            if include_forecast
            else None,
        ),
    )

    # NOTE: keep a single `mark_line` layer. Layering `mark_area` + `mark_line`
    # + `mark_point` on shared encodings makes the Vega renderer emit
    # `Infinity` / `-MAX_VALUE` SVG transforms (`translate(...,Infinity)`,
    # `<path d>` bad number) in Streamlit 1.50 — a rendering bug, not bad data.
    line = base.mark_line(strokeWidth=2.6, interpolate="monotone")

    chart = (
        line
        .properties(height=300)
        .configure_view(strokeWidth=0)
        .configure_axis(
            labelFont="Plus Jakarta Sans, sans-serif",
            labelColor="#5b6b62",
            gridColor="#e8f0e6",
            gridDash=[3, 3],
        )
    )
    return chart
