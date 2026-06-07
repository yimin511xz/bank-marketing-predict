"""Tests for model_trainer module."""

import pickle
from pathlib import Path

import pandas as pd
import pytest

from src.model_trainer import (
    CATEGORICAL_COLS,
    NUMERIC_COLS,
    build_pipeline,
    train_and_save,
)


class TestBuildPipeline:
    def test_pipeline_has_preprocessor_and_classifier(self):
        pipe = build_pipeline()
        assert "preprocessor" in pipe.named_steps
        assert "classifier" in pipe.named_steps

    def test_pipeline_can_fit_on_sample_data(self):
        data = {}
        for col in NUMERIC_COLS:
            data[col] = [0.0, 1.0, 2.0, 3.0, 4.0]
        for col in CATEGORICAL_COLS:
            data[col] = ["a", "b", "a", "b", "a"]
        data["subscribe"] = ["no", "yes", "no", "yes", "no"]
        df = pd.DataFrame(data)
        x = df.drop(columns=["subscribe"])
        y = (df["subscribe"] == "yes").astype(int)
        pipe = build_pipeline()
        pipe.fit(x, y)
        preds = pipe.predict(x)
        assert len(preds) == 5


class TestTrainAndSave:
    def test_train_produces_pipeline_file(self, monkeypatch, tmp_path):
        monkeypatch.setattr("src.model_trainer.MODEL_DIR", tmp_path)
        result = train_and_save()
        assert result["auc_mean"] >= 0.80
        assert Path(result["pipeline_path"]).exists()
        with open(result["pipeline_path"], "rb") as f:
            loaded = pickle.load(f)
        assert hasattr(loaded, "predict")

    def test_train_on_data_without_subscribe_raises(self, monkeypatch, tmp_path):
        cols = ["id"] + NUMERIC_COLS + CATEGORICAL_COLS
        fake_csv = tmp_path / "train.csv"
        fake_csv.write_text(
            ",".join(cols) + "\n" + ",".join(["1"] + ["0"] * (len(cols) - 1)) + "\n"
        )
        monkeypatch.setattr("src.data_loader.DATA_DIR", tmp_path)
        monkeypatch.setattr("src.model_trainer.MODEL_DIR", tmp_path)
        with pytest.raises(ValueError, match="Missing columns"):
            train_and_save()
