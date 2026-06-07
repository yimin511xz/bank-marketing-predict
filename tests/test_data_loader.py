"""Tests for data_loader module."""

import pytest

from src.data_loader import TRAIN_COLUMNS, load_data


class TestLoadData:
    def test_load_train_has_all_columns(self):
        df = load_data("train")
        for col in TRAIN_COLUMNS:
            assert col in df.columns
        assert len(df) > 0

    def test_load_test_has_no_subscribe(self):
        df = load_data("test")
        assert "subscribe" not in df.columns
        assert "id" in df.columns
        assert len(df) > 0

    def test_file_not_found_raises(self, monkeypatch, tmp_path):
        monkeypatch.setattr("src.data_loader.DATA_DIR", tmp_path)
        with pytest.raises(FileNotFoundError, match="Data file not found"):
            load_data("train")

    def test_invalid_dataset_name_raises(self):
        with pytest.raises(ValueError, match="dataset must be 'train' or 'test'"):
            load_data("invalid")

    def test_missing_columns_raises(self, monkeypatch, tmp_path):
        fake_csv = tmp_path / "train.csv"
        fake_csv.write_text("id,age\n1,30\n")
        monkeypatch.setattr("src.data_loader.DATA_DIR", tmp_path)
        with pytest.raises(ValueError, match="Missing columns"):
            load_data("train")
