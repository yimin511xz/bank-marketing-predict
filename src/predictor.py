"""Online predictor: loads trained pipeline and makes single predictions."""

import pickle

import pandas as pd

from src.model_trainer import CATEGORICAL_COLS, MODEL_DIR, NUMERIC_COLS

FEATURE_COLS = NUMERIC_COLS + CATEGORICAL_COLS


def load_pipeline():
    """Load the trained pipeline from disk, or None if not found."""
    path = MODEL_DIR / "pipeline.pkl"
    if not path.exists():
        return None
    with open(path, "rb") as f:
        return pickle.load(f)


def predict(features: dict):
    """Predict subscription probability for a single sample.

    Args:
        features: dict with keys matching FEATURE_COLS.

    Returns:
        dict with keys: subscribe (bool), probability (float 0-1).

    Raises:
        ValueError: if required features are missing.
        RuntimeError: if model has not been trained yet.
    """
    pipeline = load_pipeline()
    if pipeline is None:
        raise RuntimeError("Model not found. Please train the model first.")

    missing = [c for c in FEATURE_COLS if c not in features]
    if missing:
        raise ValueError(f"Missing features: {missing}")

    row = pd.DataFrame([features])[FEATURE_COLS]
    proba = float(pipeline.predict_proba(row)[0, 1])
    return {"subscribe": proba >= 0.5, "probability": round(proba, 4)}
