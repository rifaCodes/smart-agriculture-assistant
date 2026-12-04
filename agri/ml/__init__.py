"""Dynamic Machine Learning subsystem for Smart Agriculture Assistant.

All models are discovered and loaded through ``models/registry.json`` so
retraining or swapping model artifacts never requires changing UI code.
"""

from .registry import (
    MODELS_DIR,
    REGISTRY_PATH,
    get_model_meta,
    list_models_status,
    load_joblib_artifact,
    load_onnx_session,
    load_registry,
)

__all__ = [
    "MODELS_DIR",
    "REGISTRY_PATH",
    "get_model_meta",
    "list_models_status",
    "load_joblib_artifact",
    "load_onnx_session",
    "load_registry",
]
