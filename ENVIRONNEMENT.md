# Environnement Python du projet (langue des signes / CNN)

## Quelle version de Python utiliser ?

**Python 3.11** (recommandé pour ce projet sur Windows).

| Pourquoi 3.11 ? | Détail |
|-----------------|--------|
| Compatibilité | TensorFlow 2.21, MediaPipe et OpenCV ont des roues officielles stables pour 3.11. |
| Un seul interpréteur | Évite la confusion entre **Python 3.13 du Microsoft Store** et **Python 3.13 installé localement** (deux installations = double risque d’installer les paquets au mauvais endroit). |
| Espace disque | Un **seul environnement virtuel** `.venv` dans le projet concentre toutes les bibliothèques ; pas besoin de dupliquer les paquets dans le Python « global ». |

Chemin typique sur votre machine :  
`C:\Users\HP\AppData\Local\Programs\Python\Python311\python.exe`

## Réduire l’utilisation de l’espace disque

1. **Toujours utiliser le venv du projet** pour installer et lancer les scripts :
   - `.venv\Scripts\python.exe` ou `.venv\Scripts\Activate.ps1` puis `python`.
2. **Installer sans cache pip** (moins de fichiers temporaires sur le disque C:) :
   ```powershell
   .\.venv\Scripts\pip.exe install --no-cache-dir -r requirements.txt
   ```
3. **Vider le cache pip global** si le disque est plein :
   ```powershell
   pip cache purge
   ```
4. **Ne pas installer TensorFlow** à la fois sur le Store Python et sur le Python local : choisir **un** interpréteur + **un** venv.

## Création / réparation de l’environnement

À la racine du dossier du projet :

```powershell
.\setup_env.ps1
```

Ou manuellement :

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip --no-cache-dir
.\.venv\Scripts\pip.exe install --no-cache-dir -r requirements.txt
```

## Vérifier que tout fonctionne

```powershell
.\.venv\Scripts\python.exe -c "import tensorflow as tf; import cv2; import mediapipe as mp; print(tf.__version__, cv2.__version__)"
```

## Cursor / VS Code

Le dossier `.vscode` pointe l’interpréteur par défaut vers `.venv` pour ce workspace.

---

## API Kaggle depuis le terminal (solution recommandée)

Permet de télécharger le dataset **ASL Alphabet** (ou tout autre jeu public) sans cliquer dans le navigateur à chaque fois.

### 1. Nouveau token (recommandé) — tu n’as **pas** besoin de `kaggle.json`

Kaggle propose maintenant un token du type `KGAT_...`. Le client **Kaggle 2.x** l’utilise ainsi :

**Méthode A — fichier `access_token` (simple sous Windows)**  

1. Va sur [https://www.kaggle.com/settings](https://www.kaggle.com/settings) → section **API** → crée / copie ton token.  
2. Crée le dossier : `C:\Users\<TON_USER>\.kaggle\`  
3. Crée un fichier nommé exactement **`access_token`** (sans extension), ou **`access_token.txt`**.  
4. Colle **une seule ligne** : le token `KGAT_...`, enregistre.  
5. C’est tout — pas de `kaggle.json` à chercher.

**Méthode B — variable d’environnement (session courante PowerShell)**  

```powershell
$env:KAGGLE_API_TOKEN = "KGAT_ton_token_ici"
.\.venv\Scripts\kaggle.exe competitions list
```

Sous **CMD** (session courante) : `set KAGGLE_API_TOKEN=KGAT_...`

> **Sécurité :** ne colle jamais ton token dans un chat, un mail ou un dépôt Git. Si tu l’as exposé, **révoque-le** sur Kaggle et **génère-en un nouveau**.

### 2. Ancien format (optionnel) : `kaggle.json`

Si tu préfères l’ancienne méthode : **Settings → API → Create New Token** peut encore télécharger un fichier `kaggle.json` avec `username` et `key`. Tu le places dans `C:\Users\<TON_USER>\.kaggle\kaggle.json`.

> Ne commite jamais ce fichier.

### 3. Accepter les règles du dataset (une fois)

Sur la page du dataset, clique sur **Download** ou **I Understand and Accept** pour débloquer le téléchargement API.  
Dataset utilisé par défaut dans ce projet : [grassknoted/asl-alphabet](https://www.kaggle.com/datasets/grassknoted/asl-alphabet).

### 4. Installer le client et télécharger

Depuis la racine du projet (avec le venv) :

```powershell
.\.venv\Scripts\pip.exe install --no-cache-dir kaggle
.\scripts\download_asl_kaggle.ps1
```

Ou en une ligne manuelle :

```powershell
.\.venv\Scripts\kaggle.exe datasets download -d grassknoted/asl-alphabet -p dataset\raw --unzip
```

Les images se retrouvent généralement sous `dataset\raw\asl_alphabet_train\` (structure de dossiers par lettre).

### 5. Vérifier que l’API répond

```powershell
.\.venv\Scripts\kaggle.exe datasets list -s "asl alphabet"
```
