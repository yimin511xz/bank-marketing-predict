"""Tests for predictor module."""

import pickle

import pytest

from src.model_trainer import build_pipeline
from src.predictor import predict


class TestPredict:
    @pytest.fixture(autouse=True)
    def setup_model(self, monkeypatch, tmp_path):
        monkeypatch.setattr("src.predictor.MODEL_DIR", tmp_path)
        monkeypatch.setattr("src.model_trainer.MODEL_DIR", tmp_path)
        # Train on real data to have a valid pipeline
        from src.data_loader import load_data

        df = load_data("train")
        x = df.drop(columns=["subscribe", "id"])
        y = (df["subscribe"] == "yes").astype(int)
        pipe = build_pipeline()
        pipe.fit(x, y)
        with open(tmp_path / "pipeline.pkl", "wb") as f:
            pickle.dump(pipe, f)

    def test_predict_returns_bool_and_probability(self):
        result = predict(
            {
                "age": 35,
                "duration": 300,
                "campaign": 1,
                "pdays": 999,
                "previous": 0,
                "emp_var_rate": 1.4,
                "cons_price_index": 93.0,
                "cons_conf_index": -40.0,
                "lending_rate3m": 1.5,
                "nr_employed": 5100.0,
                "job": "technician",
                "marital": "married",
                "education": "high.school",
                "default": "no",
                "housing": "yes",
                "loan": "no",
                "contact": "cellular",
                "month": "may",
                "day_of_week": "mon",
                "poutcome": "nonexistent",
            }
        )
        assert isinstance(result["subscribe"], bool)
        assert 0.0 <= result["probability"] <= 1.0

    def test_missing_features_raises(self):
        with pytest.raises(ValueError, match="Missing features"):
            predict({"age": 35})

    def test_no_model_raises(self, monkeypatch, tmp_path):
        empty_dir = tmp_path / "empty_models"
        empty_dir.mkdir()
        monkeypatch.setattr("src.predictor.MODEL_DIR", empty_dir)
        with pytest.raises(RuntimeError, match="Model not found"):
            predict({"age": 35})
