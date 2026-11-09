"""Plant-disease inference supporting localized outputs.

Two modes, in priority order:
1. Trained model: if ``models/plant_disease_model.onnx`` exists.
2. Heuristic fallback: deterministic colour/texture analysis of the leaf image.
"""

from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image

from .data import DISEASE_CLASSES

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


@st.cache_resource(show_spinner=False)
def load_model():
    """Load the ONNX classifier once per server process, if configured."""
    if not MODEL_PATH.exists() or not MODEL_CLASS_NAMES:
        return None
    try:
        import onnxruntime as ort

        return ort.InferenceSession(
            str(MODEL_PATH), providers=["CPUExecutionProvider"]
        )
    except Exception:
        return None


def preprocess_leaf_image(image: Image.Image) -> np.ndarray:
    """Resize + normalize a leaf image to a 224x224 float array (HWC)."""
    resized = image.convert("RGB").resize(MODEL_INPUT_SIZE)
    return np.asarray(resized, dtype=np.float32) / 255.0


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


def predict_disease(image: Image.Image, lang: str = "bn") -> dict:
    """Predict leaf disease from PIL Image and return localized details."""
    session = load_model()

    if session is not None:
        try:
            arr = preprocess_leaf_image(image)
            tensor = np.expand_dims(arr, axis=0).astype(np.float32)

            input_name = session.get_inputs()[0].name
            output_name = session.get_outputs()[0].name
            raw_logits = session.run([output_name], {input_name: tensor})[0][0]
            probs = _softmax(raw_logits)
            best_idx = int(np.argmax(probs))
            predicted_name = MODEL_CLASS_NAMES[best_idx]
            confidence = round(float(probs[best_idx]) * 100, 1)
            method = "onnx"
        except Exception:
            session = None

    if session is None:
        features = _extract_features(image)
        scores = _heuristic_scores(features)
        predicted_name, raw_top = max(scores.items(), key=lambda item: item[1])
        all_values = np.array(list(scores.values()), dtype=np.float64)
        soft = _softmax(all_values * 3.0)
        confidence = round(float(soft.max()) * 100, 1)
        confidence = max(60.0, min(94.5, confidence))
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
        "method": method,
    }
