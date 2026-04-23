# Reconnaissance ASL par Deep Learning

Projet de classification de gestes de la langue des signes américaine (ASL) avec un CNN TensorFlow/Keras, entraîné sur le dataset `ASL Alphabet` et utilisable en temps réel via webcam avec OpenCV.

## Objectif

Le projet reconnaît les lettres de l'alphabet ASL à partir d'images de la main. Le pipeline couvre :

- le chargement du dataset ;
- l'entraînement d'un modèle CNN ;
- l'évaluation sur un jeu de test ;
- la prédiction en direct avec la webcam.

## Fonctionnalités

- Classification multi-classes des gestes ASL
- Entraînement configurable via `train.py`
- Test rapide du modèle via `test.py`
- Démo webcam temps réel via `predict_webcam.py`
- Scripts d'environnement et de téléchargement du dataset

## Structure du projet

```text
.
├── config.py
├── model.py
├── train.py
├── test.py
├── predict_webcam.py
├── requirements.txt
├── setup_env.ps1
├── ENVIRONNEMENT.md
├── ETAPES_DATASET.md
├── scripts/
│   └── download_asl_kaggle.ps1
├── dataset/
│   └── .gitkeep
└── saved_models/
    ├── .gitkeep
    └── class_names.json
```

## Prerequis

- Windows + PowerShell
- Python 3.11 recommande
- Une webcam pour la demo temps reel
- Un compte Kaggle pour telecharger le dataset

## Installation

Depuis la racine du projet :

```powershell
.\setup_env.ps1
```

Le detail de l'environnement est documente dans `ENVIRONNEMENT.md`.

## Recuperation du dataset

Le dataset n'est pas versionne dans GitHub car il est volumineux.

1. Configurer l'authentification Kaggle
2. Accepter les conditions du dataset
3. Executer :

```powershell
.\scripts\download_asl_kaggle.ps1
```

Les instructions completes sont dans `ETAPES_DATASET.md`.

## Entrainement

```powershell
.\.venv\Scripts\python.exe train.py
```

## Test du modele

```powershell
.\.venv\Scripts\python.exe test.py
```

## Prediction webcam

```powershell
.\.venv\Scripts\python.exe predict_webcam.py
```

## Fichiers non versionnes

Pour garder un depot propre et leger, les elements suivants ne sont pas pousses :

- `.venv/`
- `dataset/raw/`
- les poids du modele dans `saved_models/`

Seul `saved_models/class_names.json` est conserve car il est leger et utile pour l'inference.

## Resultats actuels

- Architecture CNN definie dans `model.py`
- Evaluation locale reussie sur le jeu de test fourni
- Integration webcam fonctionnelle

## Auteurs

- Imane Jbira
- Labib Ayachi

Encadrement : Said Belakhder
