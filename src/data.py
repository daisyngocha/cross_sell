"""Hàm đọc dữ liệu thô."""
import pandas as pd

from src.config import TEST_FILE, TRAIN_FILE


def load_raw(split: str = "train") -> pd.DataFrame:
    path = {"train": TRAIN_FILE, "test": TEST_FILE}[split]
    if not path.exists():
        raise FileNotFoundError(
            f"Không thấy {path}. Chạy: python scripts/download_data.py"
        )
    return pd.read_csv(path)
