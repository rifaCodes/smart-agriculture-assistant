"""Dynamic ML Training & Registry Generation Pipeline.

Trains, evaluates, and persists all tabular and NLP models for the Smart
Agriculture Assistant, then updates ``models/registry.json`` automatically.

Usage:
    .venv/bin/python scripts/train_ml_models.py
    .venv/bin/python scripts/train_ml_models.py --csv data/custom_field_trials.csv
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor, RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agri.data import ADVISORY_TOPICS  # noqa: E402
from agri.varieties import list_varieties  # noqa: E402

MODELS_DIR = ROOT / "models"
REGISTRY_PATH = MODELS_DIR / "registry.json"

# ---------------------------------------------------------------------------
# BRRI / BINA calibrated agronomic profiles for Bangladeshi paddy varieties.
# Used to synthesize reproducible training samples when no external field CSV
# is provided. Every variety ID matches ``data/paddy_varieties.json``.
# ---------------------------------------------------------------------------
VARIETY_PROFILES: dict[str, dict[str, Any]] = {
    "brri-dhan28": {
        "seasons": ["boro"],
        "soils": ["clay", "clay_loam"],
        "elevations": ["medium_low", "haor", "medium_high"],
        "irrigation": ["irrigated"],
        "temp": (22.0, 29.0),
        "humidity": (62.0, 78.0),
        "rainfall": (20.0, 110.0),
        "ph": (5.8, 7.0),
        "n": (105.0, 145.0),
        "p": (20.0, 35.0),
        "k": (45.0, 75.0),
        "yield_mean": 5.8,
        "yield_std": 0.45,
        "flash_flood_risk": [1, 1, 0],
    },
    "brri-dhan29": {
        "seasons": ["boro"],
        "soils": ["clay", "clay_loam"],
        "elevations": ["medium_high", "medium_low"],
        "irrigation": ["irrigated"],
        "temp": (21.0, 28.0),
        "humidity": (65.0, 80.0),
        "rainfall": (25.0, 120.0),
        "ph": (6.0, 7.2),
        "n": (125.0, 165.0),
        "p": (25.0, 40.0),
        "k": (55.0, 85.0),
        "yield_mean": 7.3,
        "yield_std": 0.55,
        "flash_flood_risk": [0, 0, 0],
    },
    "brri-dhan89": {
        "seasons": ["boro"],
        "soils": ["clay_loam", "loam", "clay"],
        "elevations": ["medium_high", "medium_low"],
        "irrigation": ["irrigated"],
        "temp": (22.0, 30.0),
        "humidity": (64.0, 80.0),
        "rainfall": (20.0, 100.0),
        "ph": (6.0, 7.3),
        "n": (130.0, 175.0),
        "p": (28.0, 45.0),
        "k": (60.0, 90.0),
        "yield_mean": 8.0,
        "yield_std": 0.60,
        "flash_flood_risk": [0, 0, 0],
    },
    "bina-dhan": {
        "seasons": ["aman"],
        "soils": ["loam", "clay_loam", "sandy_loam"],
        "elevations": ["high", "medium_high"],
        "irrigation": ["rainfed", "irrigated"],
        "temp": (26.0, 32.0),
        "humidity": (74.0, 86.0),
        "rainfall": (140.0, 280.0),
        "ph": (5.8, 6.9),
        "n": (75.0, 110.0),
        "p": (16.0, 28.0),
        "k": (35.0, 60.0),
        "yield_mean": 4.9,
        "yield_std": 0.40,
        "flash_flood_risk": [0, 0, 0],
    },
    "nazirshail": {
        "seasons": ["aman"],
        "soils": ["loam", "clay_loam"],
        "elevations": ["medium_high", "medium_low"],
        "irrigation": ["rainfed"],
        "temp": (25.0, 31.0),
        "humidity": (75.0, 88.0),
        "rainfall": (160.0, 300.0),
        "ph": (5.7, 6.8),
        "n": (55.0, 90.0),
        "p": (14.0, 24.0),
        "k": (30.0, 50.0),
        "yield_mean": 3.7,
        "yield_std": 0.35,
        "flash_flood_risk": [0, 0, 0],
    },
    "chinigura": {
        "seasons": ["aman"],
        "soils": ["sandy_loam", "loam"],
        "elevations": ["high", "medium_high"],
        "irrigation": ["rainfed"],
        "temp": (25.0, 30.5),
        "humidity": (76.0, 88.0),
        "rainfall": (170.0, 310.0),
        "ph": (5.5, 6.6),
        "n": (40.0, 70.0),
        "p": (12.0, 22.0),
        "k": (25.0, 45.0),
        "yield_mean": 2.2,
        "yield_std": 0.25,
        "flash_flood_risk": [0, 0, 0],
    },
    "kalijira": {
        "seasons": ["aman"],
        "soils": ["loam", "sandy_loam"],
        "elevations": ["medium_high", "high"],
        "irrigation": ["rainfed"],
        "temp": (24.5, 30.0),
        "humidity": (78.0, 90.0),
        "rainfall": (180.0, 320.0),
        "ph": (5.4, 6.5),
        "n": (38.0, 65.0),
        "p": (10.0, 20.0),
        "k": (25.0, 42.0),
        "yield_mean": 2.05,
        "yield_std": 0.22,
        "flash_flood_risk": [0, 0, 0],
    },
    "kataribhog": {
        "seasons": ["aman"],
        "soils": ["sandy_loam", "loam"],
        "elevations": ["high", "medium_high"],
        "irrigation": ["rainfed"],
        "temp": (24.0, 29.5),
        "humidity": (74.0, 86.0),
        "rainfall": (150.0, 270.0),
        "ph": (5.3, 6.4),
        "n": (45.0, 75.0),
        "p": (12.0, 22.0),
        "k": (28.0, 48.0),
        "yield_mean": 2.35,
        "yield_std": 0.25,
        "flash_flood_risk": [0, 0, 0],
    },
    "swarna": {
        "seasons": ["aman"],
        "soils": ["clay", "clay_loam"],
        "elevations": ["medium_low", "low"],
        "irrigation": ["rainfed", "irrigated"],
        "temp": (26.0, 32.0),
        "humidity": (76.0, 90.0),
        "rainfall": (190.0, 340.0),
        "ph": (5.8, 7.1),
        "n": (85.0, 125.0),
        "p": (18.0, 32.0),
        "k": (40.0, 65.0),
        "yield_mean": 5.5,
        "yield_std": 0.45,
        "flash_flood_risk": [0, 0, 0],
    },
}

CATEGORICAL_FEATURES = ["season", "soil_type", "elevation", "irrigation"]
NUMERIC_FEATURES = [
    "temp_c",
    "humidity_pct",
    "rainfall_mm",
    "soil_ph",
    "nitrogen_kg",
    "phosphorus_kg",
    "potassium_kg",
    "flash_flood_risk",
]


def _build_agronomic_dataset(
    samples_per_variety: int = 240, seed: int = 42
) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    valid_ids = {v["id"] for v in list_varieties()}
    rows: list[dict[str, Any]] = []

    for vid, prof in VARIETY_PROFILES.items():
        if vid not in valid_ids:
            continue
        for _ in range(samples_per_variety):
            season = str(rng.choice(prof["seasons"]))
            soil = str(rng.choice(prof["soils"]))
            elev = str(rng.choice(prof["elevations"]))
            irrig = str(rng.choice(prof["irrigation"]))
            temp = float(rng.uniform(*prof["temp"]))
            hum = float(rng.uniform(*prof["humidity"]))
            rain = float(rng.uniform(*prof["rainfall"]))
            ph = float(rng.uniform(*prof["ph"]))
            n = float(rng.uniform(*prof["n"]))
            p = float(rng.uniform(*prof["p"]))
            k = float(rng.uniform(*prof["k"]))
            flood = int(rng.choice(prof["flash_flood_risk"]))

            # Agronomic response: optimal pH (~6.2-6.8) and balanced N boost yield slightly
            ph_bonus = max(-0.35, 0.25 - abs(ph - 6.4) * 0.35)
            n_mid = sum(prof["n"]) / 2.0
            n_bonus = np.clip((n - n_mid) / 80.0, -0.35, 0.35)
            yield_tha = float(
                np.clip(
                    rng.normal(prof["yield_mean"] + ph_bonus + n_bonus, prof["yield_std"]),
                    1.2,
                    9.7,
                )
            )
            rows.append(
                {
                    "variety_id": vid,
                    "season": season,
                    "soil_type": soil,
                    "elevation": elev,
                    "irrigation": irrig,
                    "temp_c": round(temp, 1),
                    "humidity_pct": round(hum, 1),
                    "rainfall_mm": round(rain, 1),
                    "soil_ph": round(ph, 2),
                    "nitrogen_kg": round(n, 1),
                    "phosphorus_kg": round(p, 1),
                    "potassium_kg": round(k, 1),
                    "flash_flood_risk": flood,
                    "yield_tha": round(yield_tha, 2),
                }
            )

    return pd.DataFrame(rows)


def train_paddy_recommender(df: pd.DataFrame) -> tuple[dict[str, Any], dict[str, Any]]:
    """Train variety classifier + yield regressor pipelines."""
    feature_cols = CATEGORICAL_FEATURES + NUMERIC_FEATURES
    X = df[feature_cols]
    y_cls = df["variety_id"]
    y_reg = df["yield_tha"]

    X_train, X_test, y_cls_train, y_cls_test, y_reg_train, y_reg_test = train_test_split(
        X, y_cls, y_reg, test_size=0.2, random_state=42, stratify=y_cls
    )

    preprocessor_cls = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
            ("num", StandardScaler(), NUMERIC_FEATURES),
        ]
    )
    clf = Pipeline(
        steps=[
            ("prep", preprocessor_cls),
            (
                "model",
                RandomForestClassifier(
                    n_estimators=160,
                    max_depth=14,
                    min_samples_leaf=2,
                    random_state=42,
                    n_jobs=-1,
                ),
            ),
        ]
    )
    clf.fit(X_train, y_cls_train)
    cls_preds = clf.predict(X_test)
    acc = round(float(accuracy_score(y_cls_test, cls_preds)), 4)
    macro_f1 = round(float(f1_score(y_cls_test, cls_preds, average="macro")), 4)

    # Yield regressor also conditions on the selected/recommended variety_id
    reg_cats = CATEGORICAL_FEATURES + ["variety_id"]
    X_reg_train = X_train.copy()
    X_reg_train["variety_id"] = y_cls_train.values
    X_reg_test = X_test.copy()
    X_reg_test["variety_id"] = y_cls_test.values

    preprocessor_reg = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), reg_cats),
            ("num", StandardScaler(), NUMERIC_FEATURES),
        ]
    )
    reg = Pipeline(
        steps=[
            ("prep", preprocessor_reg),
            (
                "model",
                GradientBoostingRegressor(
                    n_estimators=140,
                    max_depth=4,
                    learning_rate=0.07,
                    random_state=42,
                ),
            ),
        ]
    )
    reg.fit(X_reg_train, y_reg_train)
    reg_preds = reg.predict(X_reg_test)
    r2 = round(float(r2_score(y_reg_test, reg_preds)), 4)
    mae = round(float(mean_absolute_error(y_reg_test, reg_preds)), 3)

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    cls_file = "paddy_variety_recommender.joblib"
    reg_file = "paddy_yield_regressor.joblib"
    joblib.dump(
        {
            "pipeline": clf,
            "feature_columns": feature_cols,
            "classes": list(clf.classes_),
        },
        MODELS_DIR / cls_file,
        compress=3,
    )
    joblib.dump(
        {
            "pipeline": reg,
            "feature_columns": reg_cats + NUMERIC_FEATURES,
        },
        MODELS_DIR / reg_file,
        compress=3,
    )

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cls_meta = {
        "name": "Paddy Variety Recommender",
        "task": "multiclass_classification",
        "algorithm": "RandomForestClassifier (scikit-learn)",
        "format": "joblib",
        "file": cls_file,
        "version": "1.0.0",
        "trained_at": now,
        "classes": list(clf.classes_),
        "features": feature_cols,
        "metrics": {"accuracy": acc, "macro_f1": macro_f1, "n_samples": len(df)},
        "data_source": "BRRI/BINA-calibrated agronomic profile dataset (replaceable via --csv)",
    }
    reg_meta = {
        "name": "Paddy Yield Estimator",
        "task": "regression",
        "algorithm": "GradientBoostingRegressor (scikit-learn)",
        "format": "joblib",
        "file": reg_file,
        "version": "1.0.0",
        "trained_at": now,
        "target_unit": "t/ha",
        "features": reg_cats + NUMERIC_FEATURES,
        "metrics": {"r2": r2, "mae_tha": mae, "n_samples": len(df)},
        "data_source": "BRRI/BINA-calibrated agronomic profile dataset (replaceable via --csv)",
    }
    return cls_meta, reg_meta


def train_nlp_advisor() -> dict[str, Any]:
    """Train hybrid Word + Char N-gram TF-IDF bilingual advisory retriever."""
    topic_ids: list[str] = []
    corpus: list[str] = []

    for topic_id, payload in ADVISORY_TOPICS.items():
        kws = " ".join(sorted(str(k) for k in payload.get("keywords", set())))
        ans_en = str(payload.get("answer_en", ""))
        ans_bn = str(payload.get("answer_bn", ""))
        # Upweight keywords while keeping full bilingual context
        doc = f"{topic_id} {kws} {kws} {ans_en} {ans_bn}"
        topic_ids.append(topic_id)
        corpus.append(doc.lower())

    word_vec = TfidfVectorizer(
        token_pattern=r"(?u)[\w\u0980-\u09ff]{2,}",
        ngram_range=(1, 2),
        sublinear_tf=True,
    )
    char_vec = TfidfVectorizer(
        analyzer="char_wb",
        ngram_range=(3, 5),
        sublinear_tf=True,
    )

    word_matrix = word_vec.fit_transform(corpus)
    char_matrix = char_vec.fit_transform(corpus)

    nlp_file = "nlp_advisory_tfidf.joblib"
    joblib.dump(
        {
            "topic_ids": topic_ids,
            "word_vectorizer": word_vec,
            "char_vectorizer": char_vec,
            "word_matrix": word_matrix,
            "char_matrix": char_matrix,
        },
        MODELS_DIR / nlp_file,
        compress=3,
    )

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {
        "name": "Bilingual Advisory NLP Retriever",
        "task": "semantic_retrieval",
        "algorithm": "Hybrid Word + Char N-gram TF-IDF Cosine Similarity",
        "format": "joblib",
        "file": nlp_file,
        "version": "1.0.0",
        "trained_at": now,
        "metrics": {
            "topics": len(topic_ids),
            "word_vocab": len(word_vec.vocabulary_),
            "char_vocab": len(char_vec.vocabulary_),
        },
        "data_source": "agri/data.py ADVISORY_TOPICS (Bangla + English)",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv",
        type=Path,
        default=None,
        help="Optional CSV of real field trials matching feature columns",
    )
    parser.add_argument(
        "--samples-per-variety",
        type=int,
        default=240,
        help="Synthetic BRRI-calibrated samples per variety when --csv is omitted",
    )
    args = parser.parse_args()

    if args.csv and args.csv.is_file():
        print(f"Loading field dataset from {args.csv}…")
        df = pd.read_csv(args.csv)
    else:
        print("Generating BRRI/BINA-calibrated agronomic training dataset…")
        df = _build_agronomic_dataset(samples_per_variety=args.samples_per_variety)

    print(f"Training paddy recommender + yield regressor on {len(df)} records…")
    cls_meta, reg_meta = train_paddy_recommender(df)
    print(
        f"  ✓ Recommender Accuracy={cls_meta['metrics']['accuracy']:.3f}, "
        f"Macro-F1={cls_meta['metrics']['macro_f1']:.3f}"
    )
    print(
        f"  ✓ Yield Regressor R2={reg_meta['metrics']['r2']:.3f}, "
        f"MAE={reg_meta['metrics']['mae_tha']:.3f} t/ha"
    )

    print("Training bilingual TF-IDF NLP advisory retriever…")
    nlp_meta = train_nlp_advisor()
    print(
        f"  ✓ NLP Retriever topics={nlp_meta['metrics']['topics']}, "
        f"word_vocab={nlp_meta['metrics']['word_vocab']}, "
        f"char_vocab={nlp_meta['metrics']['char_vocab']}"
    )

    # Preserve existing vision ONNX entry if already configured, or register default spec
    existing = {}
    if REGISTRY_PATH.is_file():
        try:
            existing = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    vision_default = {
        "name": "Rice Leaf Disease Vision Classifier",
        "task": "image_classification",
        "algorithm": "MobileNetV3-Small (ONNX Runtime)",
        "format": "onnx",
        "file": "plant_disease_model.onnx",
        "version": "1.0.0",
        "input_size": [224, 224],
        "input_layout": "NCHW",
        "normalize": {
            "mean": [0.485, 0.456, 0.406],
            "std": [0.229, 0.224, 0.225],
        },
        "confidence_threshold": 0.55,
        "classes": [
            "Healthy Leaf",
            "Rice Brown Spot (Bipolaris oryzae)",
            "Rice Leaf Blast (Magnaporthe oryzae)",
            "Rice Hispa (Dicladispa armigera)",
            "Rice Leaf Scald (Microdochium oryzae)",
        ],
        "data_source": "Kaggle rice-leaf-diseases-detection (train via scripts/train_rice_model.py)",
    }
    vision_meta = (existing.get("models") or {}).get("leaf_disease_onnx") or vision_default

    registry = {
        "schema": 1,
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "models": {
            "paddy_recommender": cls_meta,
            "paddy_yield": reg_meta,
            "nlp_advisor": nlp_meta,
            "leaf_disease_onnx": vision_meta,
        },
    }
    REGISTRY_PATH.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"\nWrote dynamic model registry: {REGISTRY_PATH}")


if __name__ == "__main__":
    main()
