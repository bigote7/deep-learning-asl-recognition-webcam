# Étape 2 — Récupérer le dataset ASL Alphabet (Kaggle)

Tu es sur la bonne page : **ASL Alphabet** (grassknoted), ~87k images d’entraînement, 29 classes (A–Z + space, del, nothing).

## 2.1 — Accepter le dataset (obligatoire pour l’API)

1. Connecte-toi à ton compte Kaggle (en haut à droite).
2. Sur la page du dataset, clique sur **« Download »** (bouton bleu) **une fois**, même si tu ne veux pas télécharger le ZIP à la main.  
   - Souvent, Kaggle affiche les **conditions / licence** : accepte si demandé.  
   - Cela **débloque** le téléchargement via **l’API** (`kaggle datasets download`).
3. Si tu ne fais pas cette étape, la commande API peut renvoyer une erreur du type **403** ou **forbidden**.

## 2.2 — Télécharger sur ton PC avec le terminal (recommandé)

Ouvre **PowerShell** et exécute :

```powershell
cd "C:\Users\HP\Desktop\4IIR7\Deep learning"
.\scripts\download_asl_kaggle.ps1
```

Le script enregistre tout sous :  
`dataset\raw\`  
Tu dois voir notamment un dossier **`asl_alphabet_train`** avec des sous-dossiers par classe (A, B, …, space, del, nothing).

## 2.3 — Vérifier que c’est bon

- Le dossier  
  `dataset\raw\asl_alphabet_train\`  
  contient **29 dossiers** d’images.
- Taille approximative : ~1 Go (comme indiqué sur Kaggle).

## 2.4 — Problèmes fréquents

| Symptôme | Piste |
|----------|--------|
| Erreur auth | Vérifie `C:\Users\HP\.kaggle\access_token` (une ligne, token `KGAT_...`). |
| 403 / forbidden | Retourne sur la page du dataset, clique **Download** et accepte les règles. |
| Pas assez d’espace disque | Libère de la place sur le disque **C:** avant de relancer. |

## Étape suivante (3)

Lancer l’entraînement du CNN :

```powershell
.\.venv\Scripts\python.exe train.py
```

(Voir `train.py` et `saved_models\` après l’entraînement.)
