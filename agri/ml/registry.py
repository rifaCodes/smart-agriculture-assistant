"""Configuration-driven dynamic ML Model Registry.

Reads ``models/registry.json`` (with mtime caching) and loads ``.joblib`` or
``.onnx`` artifacts on demand. Missing artifacts degrade gracefully to ``None``
so every UI surface can fall back cleanly without crashing.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

ROOT = Path(__file__).resolve().parent.parent.parent
MODELS_DIR = ROOT / "models"
REGISTRY_PATH = MODELS_DIR / "registry.json"

_registry_cache: dict[str, Any] = {"mtime": None, "data": {}}
_artifact_cache: dict[str, tuple[float, Any]] = {}


def load_registry() -> dict[str, Any]:
    """Load ``models/registry.json``, refreshing automatically when edited."""
    try:
        mtime = REGISTRY_PATH.stat().st_mtime
    except OSError:
        return {}
    if _registry_cache["mtime"] != mtime:
        try:
            data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = {}
        _registry_cache.update(mtime=mtime, data=data)
    return _registry_cache["data"]


def get_model_meta(model_id: str) -> dict[str, Any]:
    """Return metadata for a registered model (or empty dict if unknown)."""
    models = load_registry().get("models") or {}
    return dict(models.get(model_id) or {})


def resolve_artifact_path(model_id: str) -> Optional[Path]:
    """Resolve the filesystem path for a registered model artifact."""
    meta = get_model_meta(model_id)
    rel = meta.get("file")
    if not rel:
        return None
    path = (MODELS_DIR / str(rel)).resolve()
    return path if path.is_file() else None


def load_joblib_artifact(model_id: str) -> Any:
    """Load and mtime-cache a scikit-learn / joblib artifact by registry ID."""
    path = resolve_artifact_path(model_id)
    if path is None:
        return None
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return None

    cached = _artifact_cache.get(model_id)
    if cached and cached[0] == mtime:
        return cached[1]

    try:
        import joblib

        obj = joblib.load(path)
        _artifact_cache[model_id] = (mtime, obj)
        return obj
    except Exception:
        return None


def load_onnx_session(model_id: str) -> Any:
    """Load and mtime-cache an ONNX Runtime inference session by registry ID."""
    path = resolve_artifact_path(model_id)
    if path is None:
        return None
    try:
        mtime = path.stat().st_mtime
    except OSError:
        return None

    cache_key = f"onnx:{model_id}"
    cached = _artifact_cache.get(cache_key)
    if cached and cached[0] == mtime:
        return cached[1]

    try:
        import onnxruntime as ort

        session = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
        _artifact_cache[cache_key] = (mtime, session)
        return session
    except Exception:
        return None


def list_models_status() -> list[dict[str, Any]]:
    """Return a UI-friendly summary of every model in the registry."""
    registry = load_registry()
    models = registry.get("models") or {}
    rows: list[dict[str, Any]] = []
    for model_id, meta in models.items():
        path = resolve_artifact_path(model_id)
        rows.append(
            {
                "id": model_id,
                "name": meta.get("name", model_id),
                "task": meta.get("task", ""),
                "algorithm": meta.get("algorithm", ""),
                "format": meta.get("format", ""),
                "version": meta.get("version", "1.0"),
                "trained_at": meta.get("trained_at", ""),
                "available": path is not None,
                "metrics": meta.get("metrics") or {},
                "data_source": meta.get("data_source", ""),
            }
        )
    return rows
