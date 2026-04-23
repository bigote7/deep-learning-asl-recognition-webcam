# Télécharge le dataset ASL Alphabet via l'API Kaggle (terminal).
# Authentification (au choix, Kaggle CLI 2.x) :
#   A) Variable d'environnement KAGGLE_API_TOKEN=KGAT_...
#   B) Fichier texte une ligne : %USERPROFILE%\.kaggle\access_token  (ou access_token.txt)
#   C) Ancien format : %USERPROFILE%\.kaggle\kaggle.json  (username + key)
# Prérequis : accepter les règles sur la page du dataset (une fois).
#
# Usage (depuis la racine du projet) :
#   .\scripts\download_asl_kaggle.ps1

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$KaggleExe = Join-Path $Root ".venv\Scripts\kaggle.exe"
$KaggleDir = Join-Path $env:USERPROFILE ".kaggle"
$KaggleJson = Join-Path $KaggleDir "kaggle.json"
$TokenFile = Join-Path $KaggleDir "access_token"
$TokenFileTxt = Join-Path $KaggleDir "access_token.txt"

if (-not (Test-Path $KaggleExe)) {
    Write-Host "kaggle.exe introuvable. Installez les dépendances :" -ForegroundColor Yellow
    Write-Host "  .\.venv\Scripts\pip.exe install --no-cache-dir kaggle" -ForegroundColor Yellow
    exit 1
}

$hasAuth =
    [bool]$env:KAGGLE_API_TOKEN -or
    (Test-Path $TokenFile) -or
    (Test-Path $TokenFileTxt) -or
    (Test-Path $KaggleJson)

if (-not $hasAuth) {
    Write-Host "Aucune authentification Kaggle détectée." -ForegroundColor Red
    Write-Host ""
    Write-Host "Option recommandée (token KGAT_, sans kaggle.json) :" -ForegroundColor Yellow
    Write-Host "  1. Crée le fichier : $TokenFile"
    Write-Host "  2. Ouvre-le avec le Bloc-notes, colle UNE SEULE LIGNE : ton token (KGAT_...), enregistre."
    Write-Host ""
    Write-Host "Ou pour cette session PowerShell seulement :" -ForegroundColor Yellow
    Write-Host '  $env:KAGGLE_API_TOKEN = "KGAT_ton_token_ici"'
    Write-Host ""
    Write-Host "Ancien format : télécharger kaggle.json depuis https://www.kaggle.com/settings -> API"
    exit 1
}

$OutDir = Join-Path $Root "dataset\raw"
New-Item -ItemType Directory -Path $OutDir -Force | Out-Null

$Dataset = "grassknoted/asl-alphabet"
Write-Host "Téléchargement : $Dataset -> $OutDir" -ForegroundColor Cyan
Write-Host "(première fois : accepter les règles sur https://www.kaggle.com/datasets/grassknoted/asl-alphabet )" -ForegroundColor DarkGray

& $KaggleExe datasets download -d $Dataset -p $OutDir --unzip

if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host ""
Write-Host "Terminé. Vérifiez le contenu de : $OutDir" -ForegroundColor Green
