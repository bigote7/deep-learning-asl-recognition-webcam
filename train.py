"""
Entraîne le CNN sur asl_alphabet_train.
Prérequis : dataset téléchargé (voir ETAPES_DATASET.md).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import tensorflow as tf

from config import (
    BATCH_SIZE,
    CLASS_NAMES_PATH,
    EPOCHS,
    IMG_SIZE,
    MODEL_DIR,
    MODEL_PATH,
    SEED,
    TRAIN_DIR,
    VAL_SPLIT,
)
from model import build_asl_cnn


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--train_dir",
        type=Path,
        default=TRAIN_DIR,
        help="Dossier parent des 29 sous-dossiers (A, B, …).",
    )
    parser.add_argument("--epochs", type=int, default=EPOCHS)
    parser.add_argument("--batch_size", type=int, default=BATCH_SIZE)
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Reprendre depuis le checkpoint sauvegardé s'il existe.",
    )
    args = parser.parse_args()

    train_dir = args.train_dir.resolve()
    if not train_dir.is_dir():
        print(f"Dossier introuvable : {train_dir}", file=sys.stderr)
        print("Étape 2 : télécharge le dataset (ETAPES_DATASET.md).", file=sys.stderr)
        sys.exit(1)

    tf.keras.utils.set_random_seed(SEED)

    train_ds = tf.keras.utils.image_dataset_from_directory(
        train_dir,
        validation_split=VAL_SPLIT,
        subset="training",
        seed=SEED,
        image_size=IMG_SIZE,
        batch_size=args.batch_size,
    )
    val_ds = tf.keras.utils.image_dataset_from_directory(
        train_dir,
        validation_split=VAL_SPLIT,
        subset="validation",
        seed=SEED,
        image_size=IMG_SIZE,
        batch_size=args.batch_size,
    )

    class_names = train_ds.class_names
    num_classes = len(class_names)
    print(f"Classes ({num_classes}) : {class_names[:5]} …")

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    with open(CLASS_NAMES_PATH, "w", encoding="utf-8") as f:
        json.dump(class_names, f, ensure_ascii=False, indent=2)

    train_ds = train_ds.cache().prefetch(tf.data.AUTOTUNE)
    val_ds = val_ds.cache().prefetch(tf.data.AUTOTUNE)

    if args.resume and MODEL_PATH.exists():
        print(f"Reprise depuis : {MODEL_PATH}")
        model = tf.keras.models.load_model(MODEL_PATH)
    else:
        model = build_asl_cnn(IMG_SIZE, num_classes)
    model.summary()

    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(
            str(MODEL_PATH),
            monitor="val_accuracy",
            save_best_only=True,
            mode="max",
        ),
        tf.keras.callbacks.EarlyStopping(
            monitor="val_accuracy",
            patience=6,
            restore_best_weights=True,
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.5,
            patience=3,
            min_lr=1e-6,
        ),
    ]

    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=args.epochs,
        callbacks=callbacks,
    )

    final_val = history.history["val_accuracy"][-1]
    print(f"Fin entraînement — dernière val_accuracy : {final_val:.4f}")
    print(f"Meilleur modèle : {MODEL_PATH}")
    print(f"Noms des classes : {CLASS_NAMES_PATH}")


if __name__ == "__main__":
    main()
