"""Teste le modèle ASL en direct depuis la webcam."""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from pathlib import Path

import cv2
import numpy as np
import tensorflow as tf

from config import CLASS_NAMES_PATH, IMG_SIZE, MODEL_PATH


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prédiction ASL en direct depuis la webcam."
    )
    parser.add_argument("--model_path", type=Path, default=MODEL_PATH)
    parser.add_argument("--class_names_path", type=Path, default=CLASS_NAMES_PATH)
    parser.add_argument(
        "--camera_index",
        type=int,
        default=0,
        help="Index OpenCV de la caméra à ouvrir.",
    )
    parser.add_argument(
        "--confidence_threshold",
        type=float,
        default=0.70,
        help="Confiance minimale avant d'afficher une classe.",
    )
    parser.add_argument(
        "--smoothing_window",
        type=int,
        default=7,
        help="Nombre de prédictions gardées pour stabiliser l'affichage.",
    )
    return parser.parse_args()


def load_assets(
    model_path: Path,
    class_names_path: Path,
) -> tuple[tf.keras.Model, list[str]]:
    model_path = model_path.resolve()
    class_names_path = class_names_path.resolve()

    if not model_path.is_file():
        raise FileNotFoundError(f"Modèle introuvable : {model_path}")
    if not class_names_path.is_file():
        raise FileNotFoundError(f"class_names.json introuvable : {class_names_path}")

    with open(class_names_path, encoding="utf-8") as f:
        class_names: list[str] = json.load(f)

    model = tf.keras.models.load_model(model_path)
    return model, class_names


def majority_vote(history: deque[str]) -> str:
    return Counter(history).most_common(1)[0][0]


def build_roi(frame: np.ndarray) -> tuple[np.ndarray, tuple[int, int, int, int]]:
    height, width = frame.shape[:2]
    box_size = min(height, width) // 2
    x1 = max(width // 2 - box_size // 2, 0)
    y1 = max(height // 2 - box_size // 2, 0)
    x2 = min(x1 + box_size, width)
    y2 = min(y1 + box_size, height)
    return frame[y1:y2, x1:x2], (x1, y1, x2, y2)


def preprocess_roi(roi_bgr: np.ndarray) -> np.ndarray:
    roi_rgb = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(roi_rgb, IMG_SIZE)
    return np.expand_dims(resized.astype(np.float32), axis=0)


def main() -> None:
    args = parse_args()
    smoothing_window = max(args.smoothing_window, 1)
    model, class_names = load_assets(args.model_path, args.class_names_path)

    cap = cv2.VideoCapture(args.camera_index)
    if not cap.isOpened():
        raise RuntimeError(
            "Impossible d'ouvrir la webcam. Vérifie la caméra et --camera_index."
        )

    pred_history: deque[str] = deque(maxlen=smoothing_window)

    print("Webcam ouverte. Place la main dans le carré central. Appuie sur Q pour quitter.")

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Lecture webcam impossible.")
                break

            frame = cv2.flip(frame, 1)
            roi, (x1, y1, x2, y2) = build_roi(frame)
            if roi.size == 0:
                print("Zone de capture vide.")
                break

            x = preprocess_roi(roi)
            probs = model.predict(x, verbose=0)[0]
            pred_idx = int(np.argmax(probs))
            pred_label = class_names[pred_idx]
            confidence = float(probs[pred_idx])

            if confidence >= args.confidence_threshold:
                pred_history.append(pred_label)
                shown_label = majority_vote(pred_history)
                box_color = (0, 200, 0)
            else:
                pred_history.append("incertain")
                shown_label = majority_vote(pred_history)
                box_color = (0, 165, 255)

            cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
            cv2.putText(
                frame,
                f"Prediction: {shown_label}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                box_color,
                2,
            )
            cv2.putText(
                frame,
                f"Confiance: {confidence:.2f}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                box_color,
                2,
            )
            cv2.putText(
                frame,
                "Main dans le carre central - Q pour quitter",
                (20, frame.shape[0] - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2,
            )

            cv2.imshow("ASL Webcam Test", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
