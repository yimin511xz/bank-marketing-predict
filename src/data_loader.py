"""Data loading and validation for bank marketing dataset."""

from pathlib import Path

import pandas as pd

TRAIN_COLUMNS = [
    "id",
    "age",
    "job",
    "marital",
    "education",
    "default",
    "housing",
    "loan",
    "contact",
    "month",
    "day_of_week",
    "duration",
    "campaign",
    "pdays",
    "previous",
    "poutcome",
    "emp_var_rate",
    "cons_price_index",
    "cons_conf_index",
    "lending_rate3m",
    "nr_employed",
    "subscribe",
]

TEST_COLUMNS = [
    "id",
    "age",
    "job",
    "marital",
    "education",
    "default",
    "housing",
    "loan",
    "contact",
    "month",
    "day_of_week",
    "duration",
    "campaign",
    "pdays",
    "previous",
    "poutcome",
    "emp_var_rate",
    "cons_price_index",
    "cons_conf_index",
    "lending_rate3m",
    "nr_employed",
]

DATA_DIR = Path(__file__).parent.parent / "data"


def load_data(dataset: str) -> pd.DataFrame:
    """Load train or test CSV and validate column structure.

    Args:
        dataset: "train" or "test"

    Returns:
        DataFrame with validated columns.

    Raises:
        FileNotFoundError: if the CSV file does not exist.
        ValueError: if required columns are missing.
    """
    if dataset not in ("train", "test"):
        raise ValueError(f"dataset must be 'train' or 'test', got '{dataset}'")

    path = DATA_DIR / f"{dataset}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    df = pd.read_csv(path)
    expected = TRAIN_COLUMNS if dataset == "train" else TEST_COLUMNS
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in {dataset}.csv: {missing}")

    return df
