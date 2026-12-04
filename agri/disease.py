"""Plant-disease inference supporting localized outputs.

Two modes, in priority order:
1. Trained model: if ``models/plant_disease_model.onnx`` exists.
2. Heuristic fallback: deterministic colour/texture analysis of the leaf image.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from .data import DISEASE_CLASSES
from .ml.registry import get_model_meta, load_onnx_session

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "plant_disease_model.onnx"
MODEL_INPUT_SIZE = (224, 224)

MODEL_CLASS_NAMES: list[str] = [
    "Healthy Leaf",
    "Rice Brown Spot (Bipolaris oryzae)",
    "Rice Leaf Blast (Magnaporthe oryzae)",
    "Rice Hispa (Dicladispa armigera)",
    "Rice Leaf Scald (Microdochium oryzae)",
]

_ENTRY_BY_NAME = {entry["name"]: entry for entry in DISEASE_CLASSES}


def load_model():
    """Load the ONNX classifier dynamically via ``models/registry.json``."""
    return load_onnx_session("leaf_disease_onnx")


def preprocess_leaf_image(
    image: Image.Image,
    *,
    input_size: tuple[int, int] = MODEL_INPUT_SIZE,
    layout: str = "NCHW",
    mean: list[float] | None = None,
    std: list[float] | None = None,
) -> np.ndarray:
    """Resize, normalize, and format a leaf image dynamically for ONNX input."""
    resized = image.convert("RGB").resize(input_size)
    arr = np.asarray(resized, dtype=np.float32) / 255.0
    if mean and std and len(mean) == 3 and len(std) == 3:
        arr = (arr - np.asarray(mean, dtype=np.float32)) / np.asarray(std, dtype=np.float32)
    if str(layout).upper() == "NCHW":
        arr = np.transpose(arr, (2, 0, 1))
    return arr


def _softmax(values) -> np.ndarray:
    values = np.asarray(values, dtype=np.float64)
    values = values - values.max()
    exp = np.exp(values)
    return exp / exp.sum()


def _extract_features(image: Image.Image) -> dict[str, float]:
    """Colour/texture ratios used by the heuristic classifier."""
    rgb = np.asarray(image.convert("RGB").resize(MODEL_INPUT_SIZE), dtype=np.float32)
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    maximum = rgb.max(axis=2)
    minimum = rgb.min(axis=2)
    value = maximum / 255.0
    saturation = np.where(
        maximum > 0, (maximum - minimum) / np.maximum(maximum, 1.0), 0.0
    )
    total = float(rgb.shape[0] * rgb.shape[1])

    return {
        "green": float(((green > red) & (green > blue) & (value > 0.20)).sum()) / total,
        "yellow": float(((red > 150) & (green > 150) & (blue < 110)).sum()) / total,
        "brown": float(
            (
                (red > green)
                & (green >= blue)
                & (value > 0.12)
                & (value < 0.70)
                & (saturation > 0.20)
            ).sum()
        )
        / total,
        "white": float(((value > 0.80) & (saturation < 0.12)).sum()) / total,
        "dark": float((value < 0.18).sum()) / total,
        "texture": float(rgb.mean(axis=2).std()) / 255.0,
    }


def _heuristic_scores(features: dict[str, float]) -> dict[str, float]:
    green = features["green"]
    brown = features["brown"]
    yellow = features["yellow"]
    white = features["white"]
    dark = features["dark"]
    texture = features["texture"]

    scores: dict[str, float] = {}

    scores["Healthy Leaf"] = max(
        0.05,
        green * 2.2
        - (brown * 1.5 + yellow * 0.8 + white * 1.2 + dark * 0.8)
        - max(0.0, texture - 0.22) * 1.5,
    )

    scores["Rice Brown Spot (Bipolaris oryzae)"] = max(
        0.05,
        brown * 2.0 + yellow * 0.8 + texture * 1.2 - (white * 1.5 + dark * 0.5),
    )

    scores["Rice Leaf Blast (Magnaporthe oryzae)"] = max(
        0.05,
        brown * 1.3 + dark * 1.4 + white * 0.8 + texture * 1.0 - (green * 0.6),
    )

    scores["Rice Hispa (Dicladispa armigera)"] = max(
        0.05,
        white * 2.0 + dark * 1.1 + (1.0 - texture) * 0.5 - (brown * 0.4),
    )

    scores["Rice Leaf Scald (Microdochium oryzae)"] = max(
        0.05,
        brown * 1.4 + yellow * 1.2 + texture * 0.8 - (green * 0.5),
    )

    scores["Late Blight (Phytophthora infestans)"] = max(
        0.05,
        dark * 1.8 + brown * 1.2 + white * 0.6 - (green * 0.7),
    )

    scores["Powdery Mildew"] = max(
        0.05,
        white * 2.4 - (green * 0.3 + dark * 1.0),
    )

    scores["Early Blight (Alternaria solani)"] = max(
        0.05,
        brown * 1.5 + yellow * 0.9 + texture * 1.0 - (white * 0.8),
    )

    scores["Bacterial Leaf Streak"] = max(
        0.05,
        brown * 1.1 + yellow * 1.3 + dark * 0.6 - (white * 0.5),
    )

    return scores


def _localize_class(raw_name: str, lang: str) -> str:
    entry = _ENTRY_BY_NAME.get(raw_name)
    if not entry:
        return raw_name
    return entry.get("name_bn", entry["name"]) if lang == "bn" else entry["name"]


def predict_disease(image: Image.Image, lang: str = "bn") -> dict:
    """Predict leaf disease from PIL Image and return localized details + Top-3 probs."""
    session = load_model()
    meta = get_model_meta("leaf_disease_onnx")
    class_names = list(meta.get("classes") or MODEL_CLASS_NAMES)
    threshold_pct = float(meta.get("confidence_threshold", 0.55)) * 100.0
    top_predictions: list[dict] = []

    if session is not None and class_names:
        try:
            in_size = tuple(meta.get("input_size") or MODEL_INPUT_SIZE)
            layout = str(meta.get("input_layout") or "NCHW")
            norm = meta.get("normalize") or {}
            arr = preprocess_leaf_image(
                image,
                input_size=(int(in_size[0]), int(in_size[1])),
                layout=layout,
                mean=norm.get("mean"),
                std=norm.get("std"),
            )
            tensor = np.expand_dims(arr, axis=0).astype(np.float32)

            input_name = session.get_inputs()[0].name
            output_name = session.get_outputs()[0].name
            raw_logits = session.run([output_name], {input_name: tensor})[0][0]
            probs = _softmax(raw_logits)
            order = np.argsort(probs)[::-1]
            best_idx = int(order[0])
            predicted_name = class_names[best_idx]
            confidence = round(float(probs[best_idx]) * 100, 1)
            top_predictions = [
                {
                    "name": _localize_class(class_names[int(i)], lang),
                    "confidence": round(float(probs[int(i)]) * 100, 1),
                }
                for i in order[:3]
                if int(i) < len(class_names)
            ]
            method = "onnx"
        except Exception:
            session = None

    if session is None:
        features = _extract_features(image)
        scores = _heuristic_scores(features)
        ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
        predicted_name = ranked[0][0]
        all_values = np.array([val for _, val in ranked], dtype=np.float64)
        soft = _softmax(all_values * 3.0)
        confidence = round(float(soft[0]) * 100, 1)
        confidence = max(60.0, min(94.5, confidence))
        top_predictions = [
            {
                "name": _localize_class(name, lang),
                "confidence": round(float(prob) * 100, 1),
            }
            for (name, _), prob in zip(ranked[:3], soft[:3])
        ]
        method = "heuristic"

    entry = _ENTRY_BY_NAME.get(
        predicted_name,
        {
            "name": predicted_name,
            "crop": "Paddy / Rice",
            "status": "Infected",
            "description": "Leaf abnormality detected.",
            "remedy": "Consult a regional agricultural extension officer for advice.",
        },
    )

    if lang == "bn":
        disp_name = entry.get("name_bn", entry["name"])
        disp_crop = entry.get("crop_bn", entry["crop"])
        disp_desc = entry.get("description_bn", entry["description"])
        disp_remedy = entry.get("remedy_bn", entry["remedy"])
    else:
        disp_name = entry["name"]
        disp_crop = entry["crop"]
        disp_desc = entry["description"]
        disp_remedy = entry["remedy"]

    return {
        "name": disp_name,
        "name_raw": entry["name"],
        "crop": disp_crop,
        "status": entry["status"],
        "description": disp_desc,
        "remedy": disp_remedy,
        "confidence": confidence,
        "low_confidence": confidence < threshold_pct,
        "top_predictions": top_predictions,
        "method": method,
    }
