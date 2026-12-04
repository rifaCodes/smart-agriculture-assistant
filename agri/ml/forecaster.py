"""Dynamic 7-day crop price forecaster using regularized trend regression.

Fits a lightweight Ridge regression with linear + gentle curvature features
directly on the observed price series so any new crop or updated market series
is forecasted dynamically without hardcoded numbers.
"""

from __future__ import annotations

from typing import Any, Sequence

import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import PolynomialFeatures


def forecast_series(
    values: Sequence[float], horizon: int = 7
) -> dict[str, Any]:
    """Forecast ``horizon`` future steps from an observed numeric price series."""
    y = np.asarray(values, dtype=np.float64)
    n = len(y)
    if n < 3:
        last = float(y[-1]) if n else 0.0
        return {
            "forecast": [round(last, 2)] * horizon,
            "delta_pct": 0.0,
            "direction": "stable",
            "residual_std": 0.0,
        }

    x_hist = np.arange(n, dtype=np.float64).reshape(-1, 1)
    x_future = np.arange(n, n + horizon, dtype=np.float64).reshape(-1, 1)

    poly = PolynomialFeatures(degree=2, include_bias=False)
    # High alpha dampens quadratic curvature so multi-day forecasts stay realistic
    model = Ridge(alpha=18.0)
    model.fit(poly.fit_transform(x_hist), y)

    hist_pred = model.predict(poly.transform(x_hist))
    residual_std = float(np.std(y - hist_pred))

    raw_future = model.predict(poly.transform(x_future))
    # Anchor smoothly to the latest observed point to prevent jump artifacts
    offset = y[-1] - hist_pred[-1]
    decay = np.exp(-np.arange(1, horizon + 1) / 3.5)
    adjusted = np.maximum(1.0, raw_future + offset * decay)

    delta_pct = round(float((adjusted[-1] - y[-1]) / max(y[-1], 1e-6) * 100.0), 1)
    if delta_pct >= 1.5:
        direction = "up"
    elif delta_pct <= -1.5:
        direction = "down"
    else:
        direction = "stable"

    return {
        "forecast": [round(float(v), 2) for v in adjusted],
        "delta_pct": delta_pct,
        "direction": direction,
        "residual_std": round(residual_std, 3),
    }


def forecast_all_crops(
    series_data: dict[str, Sequence[float]], horizon: int = 7
) -> dict[str, dict[str, Any]]:
    """Forecast every crop series in ``series_data``."""
    return {
        crop: forecast_series(vals, horizon=horizon)
        for crop, vals in series_data.items()
    }
