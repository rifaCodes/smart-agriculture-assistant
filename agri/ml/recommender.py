"""Dynamic Paddy Variety & Yield ML Recommender.

Loads the trained ``RandomForestClassifier`` and ``GradientBoostingRegressor``
pipelines from ``models/registry.json`` and joins predictions with verified
variety metadata from ``data/paddy_varieties.json``.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from ..varieties import get_variety, localized
from .registry import get_model_meta, load_joblib_artifact

# Friendly labels for feature-importance explanations
_FEATURE_LABELS = {
    "season": ("মৌসুম", "Season"),
    "soil_type": ("মাটির ধরন", "Soil type"),
    "elevation": ("জমির উচ্চতা", "Land elevation"),
    "irrigation": ("সেচ ব্যবস্থা", "Irrigation"),
    "temp_c": ("তাপমাত্রা", "Temperature"),
    "humidity_pct": ("আর্দ্রতা", "Humidity"),
    "rainfall_mm": ("বৃষ্টিপাত", "Rainfall"),
    "soil_ph": ("মাটির pH", "Soil pH"),
    "nitrogen_kg": ("নাইট্রোজেন (N)", "Nitrogen (N)"),
    "phosphorus_kg": ("ফসফরাস (P)", "Phosphorus (P)"),
    "potassium_kg": ("পটাশিয়াম (K)", "Potassium (K)"),
    "flash_flood_risk": ("আগাম বন্যার ঝুঁকি", "Flash-flood risk"),
}


def _top_feature_drivers(clf_pipeline: Any, lang: str = "bn", top_k: int = 4) -> list[dict[str, Any]]:
    """Aggregate one-hot + numeric importances back to human-readable factors."""
    try:
        prep = clf_pipeline.named_steps["prep"]
        model = clf_pipeline.named_steps["model"]
        importances = model.feature_importances_
        raw_names = prep.get_feature_names_out()
    except Exception:
        return []

    grouped: dict[str, float] = {}
    for raw_name, imp in zip(raw_names, importances):
        # Strip transformer prefix ('cat__' or 'num__')
        clean = str(raw_name).split("__", 1)[-1]
        base = clean
        for known in _FEATURE_LABELS:
            if clean == known or clean.startswith(known + "_"):
                base = known
                break
        grouped[base] = grouped.get(base, 0.0) + float(imp)

    total = sum(grouped.values()) or 1.0
    ranked = sorted(grouped.items(), key=lambda x: x[1], reverse=True)[:top_k]
    idx = 0 if lang == "bn" else 1
    return [
        {
            "key": k,
            "label": _FEATURE_LABELS.get(k, (k, k))[idx],
            "weight_pct": round(v / total * 100.0, 1),
        }
        for k, v in ranked
    ]


def recommend_paddy(
    *,
    season: str,
    soil_type: str,
    elevation: str,
    irrigation: str,
    temp_c: float,
    humidity_pct: float,
    rainfall_mm: float,
    soil_ph: float,
    nitrogen_kg: float,
    phosphorus_kg: float,
    potassium_kg: float,
    flash_flood_risk: int = 0,
    lang: str = "bn",
    top_k: int = 3,
) -> dict[str, Any]:
    """Predict Top-K suitable paddy varieties and expected yield (t/ha)."""
    cls_bundle = load_joblib_artifact("paddy_recommender")
    reg_bundle = load_joblib_artifact("paddy_yield")

    if not cls_bundle or not reg_bundle:
        return {
            "available": False,
            "recommendations": [],
            "drivers": [],
            "metrics": {},
        }

    base_row = {
        "season": season,
        "soil_type": soil_type,
        "elevation": elevation,
        "irrigation": irrigation,
        "temp_c": float(temp_c),
        "humidity_pct": float(humidity_pct),
        "rainfall_mm": float(rainfall_mm),
        "soil_ph": float(soil_ph),
        "nitrogen_kg": float(nitrogen_kg),
        "phosphorus_kg": float(phosphorus_kg),
        "potassium_kg": float(potassium_kg),
        "flash_flood_risk": int(flash_flood_risk),
    }

    clf = cls_bundle["pipeline"]
    reg = reg_bundle["pipeline"]
    classes = list(cls_bundle["classes"])

    X_cls = pd.DataFrame([base_row], columns=cls_bundle["feature_columns"])
    probs = clf.predict_proba(X_cls)[0]
    order = np.argsort(probs)[::-1][:top_k]

    recommendations: list[dict[str, Any]] = []
    for idx in order:
        vid = str(classes[int(idx)])
        prob = round(float(probs[int(idx)]) * 100.0, 1)

        reg_row = dict(base_row, variety_id=vid)
        X_reg = pd.DataFrame([reg_row], columns=reg_bundle["feature_columns"])
        pred_yield = round(float(np.clip(reg.predict(X_reg)[0], 1.2, 9.7)), 2)

        variety = get_variety(vid) or {}
        name_bn = localized(variety.get("name"), "bn", vid)
        name_en = localized(variety.get("name"), "en", vid)
        subtitle = localized(variety.get("subtitle"), lang)
        stats = variety.get("stats") or {}
        price_kg = localized(stats.get("price_kg"), lang)
        duration = localized(stats.get("duration"), lang)
        img_key = (variety.get("image") or {}).get("primary", "paddy")

        recommendations.append(
            {
                "variety_id": vid,
                "name": name_bn if lang == "bn" else name_en,
                "name_alt": name_en if lang == "bn" else name_bn,
                "subtitle": subtitle,
                "match_pct": prob,
                "predicted_yield_tha": pred_yield,
                "price_kg": price_kg,
                "duration": duration,
                "image_key": img_key,
            }
        )

    cls_meta = get_model_meta("paddy_recommender")
    reg_meta = get_model_meta("paddy_yield")
    return {
        "available": True,
        "recommendations": recommendations,
        "drivers": _top_feature_drivers(clf, lang=lang),
        "metrics": {
            "accuracy": (cls_meta.get("metrics") or {}).get("accuracy"),
            "macro_f1": (cls_meta.get("metrics") or {}).get("macro_f1"),
            "r2": (reg_meta.get("metrics") or {}).get("r2"),
            "mae_tha": (reg_meta.get("metrics") or {}).get("mae_tha"),
        },
        "algorithm": cls_meta.get("algorithm", "RandomForestClassifier"),
    }
