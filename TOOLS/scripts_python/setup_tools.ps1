# Script d'installation des outils de comptabilité – Maroc
# Exécuter en tant qu'Administrateur

Write-Host "=== INSTALLATION OUTILS COMPTABILITÉ MAROC ===" -ForegroundColor Cyan

# 1. Installer Chocolatey (package manager pour Windows)
Write-Host "[1/5] Installation de Chocolatey..." -ForegroundColor Yellow
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
Invoke-Expression ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Rafraîchir PATH
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")

# 2. Installer Python
Write-Host "[2/5] Installation de Python..." -ForegroundColor Yellow
choco install python -y
python -m pip install --upgrade pip

# 3. Installer GnuCash
Write-Host "[3/5] Installation de GnuCash..." -ForegroundColor Yellow
choco install gnucash -y

# 4. Installer outils Python comptabilité
Write-Host "[4/5] Installation des librairies Python..." -ForegroundColor Yellow
python -m pip install jinja2 openpyxl xlsxwriter

# 5. Configurer l'environnement
Write-Host "[5/5] Configuration..." -ForegroundColor Yellow
$bk = "$env:USERPROFILE\Desktop\BOOKKEEPING"
# Créer un raccourci PowerShell pour lancer les scripts
$shortcut = @"
`$bk = "$env:USERPROFILE\Desktop\BOOKKEEPING"
Write-Host "=== BOOKKEEPING MAROC ===" -ForegroundColor Cyan
Write-Host "Scripts disponibles dans: `$bk\TOOLS\scripts_python"
Write-Host "1. Invoice Generator: python `$bk\TOOLS\scripts_python\invoice_generator.py"
Write-Host "2. TVA Manager: python `$bk\TOOLS\scripts_python\morocco_tva_manager.py"
Write-Host "3. Client Ledger: python `$bk\TOOLS\scripts_python\client_ledger.py"
"@
Set-Content -Path "$env:USERPROFILE\Desktop\BOOKKEEPING\LAUNCH.ps1" -Value $shortcut

Write-Host "=== INSTALLATION TERMINÉE ===" -ForegroundColor Green
Write-Host "Dossier: $env:USERPROFILE\Desktop\BOOKKEEPING" -ForegroundColor Green
