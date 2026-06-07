"""Model training pipeline for bank marketing subscription prediction."""

import pickle
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data_loader import load_data

MODEL_DIR = Path(__file__).parent.parent / "models"

NUMERIC_COLS = [
    "age",
    "duration",
    "campaign",
    "pdays",
    "previous",
    "emp_var_rate",
    "cons_price_index",
    "cons_conf_index",
    "lending_rate3m",
    "nr_employed",
]

CATEGORICAL_COLS = [
    "job",
    "marital",
    "education",
    "default",
    "housing",
    "loan",
    "contact",
    "month",
    "day_of_week",
    "poutcome",
]

TARGET_COL = "subscribe"


def build_pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_COLS),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CATEGORICAL_COLS),
        ],
    )
    return Pipeline(
        [
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(n_estimators=150, max_depth=12, random_state=42)),
        ]
    )


def train_and_save() -> dict:
    """Train model on train.csv and save artifacts to models/.

    Returns:
        dict with keys: auc_mean, auc_std, pipeline_path
    """
    df = load_data("train")
    x = df.drop(columns=[TARGET_COL, "id"])
    y = (df[TARGET_COL] == "yes").astype(int)

    pipeline = build_pipeline()

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_val_score(pipeline, x, y, cv=cv, scoring="roc_auc")
    auc_mean = float(scores.mean())
    auc_std = float(scores.std())

    if auc_mean < 0.80:
        raise RuntimeError(f"Model AUC {auc_mean:.4f} below threshold 0.80")

    pipeline.fit(x, y)

    MODEL_DIR.mkdir(exist_ok=True)
    path = MODEL_DIR / "pipeline.pkl"
    with open(path, "wb") as f:
        pickle.dump(pipeline, f)

    return {"auc_mean": auc_mean, "auc_std": auc_std, "pipeline_path": str(path)}


if __name__ == "__main__":
    result = train_and_save()
    print(f"AUC: {result['auc_mean']:.4f} ± {result['auc_std']:.4f}")
    print(f"Model saved to: {result['pipeline_path']}")
