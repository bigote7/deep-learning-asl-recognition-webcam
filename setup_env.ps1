# Environnement du projet : Python 3.11 + venv local
# Usage : dans PowerShell, à la racine du projet :
#   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned   # une seule fois si besoin
#   .\setup_env.ps1

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

Write-Host "=== Configuration environnement (Python 3.11 + .venv) ===" -ForegroundColor Cyan

# Python 3.11 uniquement (py launcher Windows, puis chemin local courant)
if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "Création de .venv avec Python 3.11 ..."
    try {
        & py -3.11 -m venv .venv
    } catch {
        $Local311 = "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe"
        if (Test-Path $Local311) {
            & $Local311 -m venv .venv
        } else {
            throw "Installez Python 3.11 depuis python.org ou activez 'py -3.11'."
        }
    }
} else {
    Write-Host ".venv existe déjà."
}

$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"
$VenvPip = Join-Path $Root ".venv\Scripts\pip.exe"

Write-Host "Mise à jour pip (sans cache disque) ..."
& $VenvPython -m pip install --upgrade pip --no-cache-dir

Write-Host "Installation des dépendances (sans cache pip = moins d'espace temporaire) ..."
& $VenvPip install --no-cache-dir -r requirements.txt

Write-Host ""
Write-Host "Terminé. Interpréteur à utiliser :" -ForegroundColor Green
Write-Host "  $VenvPython"
Write-Host ""
Write-Host "Activer la session courante :" -ForegroundColor Green
Write-Host "  .\.venv\Scripts\Activate.ps1"
