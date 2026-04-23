"""
Évalue le modèle sur le jeu de test Kaggle (1 image par classe, nom *_test.jpg).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import tensorflow as tf

from config import CLASS_NAMES_PATH, IMG_SIZE, MODEL_PATH, TEST_DIR


def _true_label_from_filename(path: Path) -> str:
    stem = path.stem
    if not stem.endswith("_test"):
        raise ValueError(f"Nom de fichier inattendu (attendu *_test.jpg) : {path.name}")
    return stem[: -len("_test")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model_path", type=Path, default=MODEL_PATH)
    parser.add_argument("--test_dir", type=Path, default=TEST_DIR)
    parser.add_argument("--class_names_path", type=Path, default=CLASS_NAMES_PATH)
    args = parser.parse_args()

    model_path = args.model_path.resolve()
    test_dir = args.test_dir.resolve()
    class_names_path = args.class_names_path.resolve()

    if not model_path.is_file():
        print(f"Modèle introuvable : {model_path}", file=sys.stderr)
        print("Lance d'abord train.py ou indique --model_path.", file=sys.stderr)
        sys.exit(1)
    if not test_dir.is_dir():
        print(f"Dossier test introuvable : {test_dir}", file=sys.stderr)
        sys.exit(1)
    if not class_names_path.is_file():
        print(f"class_names.json introuvable : {class_names_path}", file=sys.stderr)
        sys.exit(1)

    with open(class_names_path, encoding="utf-8") as f:
        class_names: list[str] = json.load(f)
    label_to_index = {name: i for i, name in enumerate(class_names)}

    model = tf.keras.models.load_model(model_path)

    paths = sorted(p for p in test_dir.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
    if not paths:
        print(f"Aucune image dans {test_dir}", file=sys.stderr)
        sys.exit(1)

    correct = 0
    for path in paths:
        true_label = _true_label_from_filename(path)
        if true_label not in label_to_index:
            print(f"Étiquette inconnue pour {path.name} : {true_label}", file=sys.stderr)
            continue

        img = tf.keras.utils.load_img(path, target_size=IMG_SIZE)
        x = tf.keras.utils.img_to_array(img)
        x = np.expand_dims(x, axis=0)

        probs = model.predict(x, verbose=0)[0]
        pred_idx = int(np.argmax(probs))
        pred_label = class_names[pred_idx]

        ok = pred_label == true_label
        if ok:
            correct += 1
        mark = "OK" if ok else "KO"
        print(f"{mark}  {path.name}: attendu={true_label}  prédit={pred_label}")

    n = len(paths)
    acc = correct / n if n else 0.0
    print(f"\nExactitude sur le jeu test (fichiers) : {correct}/{n} = {acc:.4f}")


if __name__ == "__main__":
    main()
