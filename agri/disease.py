"""Plant-disease inference.

Two modes, in priority order:

1. Trained model: if ``models/plant_disease_model.onnx`` exists AND
   ``MODEL_CLASS_NAMES`` is populated with the model's output order, an ONNX
   classifier is used.
2. Heuristic fallback: a deterministic colour/texture analysis of the leaf
   image. This is an *estimate*, not a validated diagnosis, and is clearly
   labelled as such in the UI. It exists so results depend on the actual photo
   instead of being random.
"""

from pathlib import Path

import numpy as np
import streamlit as st
from PIL import Image

from .data import DISEASE_CLASSES

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "plant_disease_model.onnx"
MODEL_INPUT_SIZE = (224, 224)

# Classes expected by trained rice disease classifiers or multi-crop ONNX models.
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

    return {
        "Healthy Leaf": 0.20 + 1.8 * green - 1.3 * (brown + yellow + white),
        "Early Blight (Alternaria solani)": (
            1.5 * brown + 0.7 * dark + 0.6 * texture - 0.5 * green
        ),
        "Late Blight (Phytophthora infestans)": (
            1.1 * brown + 1.2 * white + 0.5 * texture - 0.4 * green
        ),
        "Powdery Mildew": 2.4 * white + 0.2 * texture - 0.9 * green,
        "Bacterial Leaf Streak": (
            1.3 * yellow + 0.8 * brown + 0.7 * texture - 0.6 * green
        ),
    }


def _build_result(entry: dict, confidence: float, method: str) -> dict:
    return {
        "name": entry["name"],
        "crop": entry["crop"],
        "status": entry["status"],
        "description": entry["description"],
        "remedy": entry["remedy"],
        "confidence": round(float(confidence), 1),
        "method": method,
    }


def _predict_with_heuristic(image: Image.Image) -> dict:
    scores = _heuristic_scores(_extract_features(image))
    names = list(scores)
    probabilities = _softmax([scores[name] for name in names])
    best = int(np.argmax(probabilities))
    confidence = float(np.clip(probabilities[best] * 100.0, 55.0, 98.0))
    return _build_result(_ENTRY_BY_NAME[names[best]], confidence, "heuristic")


def _predict_with_model(session, image: Image.Image) -> dict | None:
    batch = preprocess_leaf_image(image)[None, ...]           # (1, H, W, C)
    batch = np.transpose(batch, (0, 3, 1, 2)).astype(np.float32)  # (1, C, H, W)
    input_name = session.get_inputs()[0].name
    outputs = session.run(None, {input_name: batch})
    probabilities = _softmax(np.asarray(outputs[0]).ravel())

    index = int(np.argmax(probabilities))
    if index >= len(MODEL_CLASS_NAMES):
        return None

    entry = _ENTRY_BY_NAME.get(MODEL_CLASS_NAMES[index])
    if entry is None:
        return None

    return _build_result(entry, float(probabilities[index]) * 100.0, "trained model")


def predict_disease(image: Image.Image) -> dict:
    """Return a diagnosis dict; uses a trained model when available."""
    session = load_model()
    if session is not None:
        try:
            result = _predict_with_model(session, image)
            if result is not None:
                return result
        except Exception:
            pass  # fall back to the heuristic if the model fails

    return _predict_with_heuristic(image)
