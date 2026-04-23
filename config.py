"""Chemins et hyperparamètres par défaut pour le projet ASL."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_RAW = ROOT / "dataset" / "raw"
# Le ZIP/Extraction crée parfois une double imbrication :
# dataset/raw/asl_alphabet_train/asl_alphabet_train/{A,B,...}
TRAIN_DIR = DATA_RAW / "asl_alphabet_train" / "asl_alphabet_train"
TEST_DIR = DATA_RAW / "asl_alphabet_test" / "asl_alphabet_test"
MODEL_DIR = ROOT / "saved_models"
MODEL_PATH = MODEL_DIR / "asl_cnn_best.keras"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.json"

IMG_SIZE = (96, 96)
BATCH_SIZE = 32
EPOCHS = 40
VAL_SPLIT = 0.2
SEED = 42
