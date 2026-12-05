"""Tải dataset Kaggle "Health Insurance Cross Sell Prediction" vào data/raw/.

Yêu cầu: pip install kaggle, và file API token ~/.kaggle/kaggle.json
(Windows: C:\\Users\\<user>\\.kaggle\\kaggle.json) hoặc biến môi trường
KAGGLE_USERNAME / KAGGLE_KEY. Tạo token tại https://www.kaggle.com/settings -> API.

Cách dùng:
    python scripts/download_data.py           # tải nếu chưa có
    python scripts/download_data.py --force   # tải lại
"""
import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import DATA_RAW, KAGGLE_DATASET, TEST_FILE, TRAIN_FILE  # noqa: E402

EXPECTED_COLS = {
    "id", "Gender", "Age", "Driving_License", "Region_Code", "Previously_Insured",
    "Vehicle_Age", "Vehicle_Damage", "Annual_Premium", "Policy_Sales_Channel", "Vintage",
}


def download(force: bool = False) -> None:
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    if TRAIN_FILE.exists() and TEST_FILE.exists() and not force:
        print(f"Đã có dữ liệu trong {DATA_RAW}, bỏ qua (dùng --force để tải lại).")
        return

    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
    except ImportError:
        sys.exit("Chưa cài kaggle: pip install kaggle")

    api = KaggleApi()
    try:
        api.authenticate()
    except Exception as e:  # thiếu kaggle.json
        sys.exit(
            f"Không xác thực được Kaggle API ({e}).\n"
            "Cách thủ công: tải zip tại "
            f"https://www.kaggle.com/datasets/{KAGGLE_DATASET} rồi giải nén train.csv, "
            f"test.csv vào {DATA_RAW}"
        )

    print(f"Đang tải {KAGGLE_DATASET} ...")
    api.dataset_download_files(KAGGLE_DATASET, path=str(DATA_RAW), unzip=False, quiet=False)
    for z in DATA_RAW.glob("*.zip"):
        with zipfile.ZipFile(z) as zf:
            zf.extractall(DATA_RAW)
        z.unlink()


def validate() -> None:
    import pandas as pd

    for path, need_target in [(TRAIN_FILE, True), (TEST_FILE, False)]:
        if not path.exists():
            sys.exit(f"Thiếu file {path}")
        df = pd.read_csv(path, nrows=5)
        missing = EXPECTED_COLS - set(df.columns)
        if need_target and "Response" not in df.columns:
            missing.add("Response")
        if missing:
            sys.exit(f"{path.name} thiếu cột: {sorted(missing)}")
        n = sum(1 for _ in open(path, encoding="utf-8")) - 1
        print(f"OK {path.name}: {n:,} dòng")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--force", action="store_true")
    args = p.parse_args()
    download(force=args.force)
    validate()
