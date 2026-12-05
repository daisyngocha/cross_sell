"""Cấu hình đường dẫn và hằng số dùng chung."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_INTERIM = ROOT / "data" / "interim"
DATA_PROCESSED = ROOT / "data" / "processed"
MODELS_DIR = ROOT / "models"
FIGURES_DIR = ROOT / "reports" / "figures"

KAGGLE_DATASET = "anmolkumar/health-insurance-cross-sell-prediction"
TRAIN_FILE = DATA_RAW / "train.csv"
TEST_FILE = DATA_RAW / "test.csv"

ID_COL = "id"
TARGET = "Response"
CATEGORICAL_COLS = ["Gender", "Vehicle_Age", "Vehicle_Damage", "Region_Code", "Policy_Sales_Channel"]
BINARY_COLS = ["Driving_License", "Previously_Insured"]
NUMERIC_COLS = ["Age", "Annual_Premium", "Vintage"]

RANDOM_STATE = 42
