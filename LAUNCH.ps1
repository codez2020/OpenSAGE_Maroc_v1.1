$bk = "$env:USERPROFILE\Desktop\BOOKKEEPING"

# Ensure Python is in PATH
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*C:\Python314*") {
    [Environment]::SetEnvironmentVariable("Path", "C:\Python314;C:\Python314\Scripts;$userPath", "User")
}
$env:Path = [Environment]::GetEnvironmentVariable("Path", "User") + ";" + [Environment]::GetEnvironmentVariable("Path", "Machine")

Clear-Host
Write-Host "╔════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║      BOOKKEEPING MAROC - 2026         ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

Write-Host "▸ OUTILS INSTALLÉS" -ForegroundColor Yellow
Write-Host "  Python $(python --version 2>&1) + GnuCash 5.15 + Odoo 17.0"
Write-Host ""

Write-Host "▸ SCRIPTS PYTHON" -ForegroundColor Yellow
Write-Host "  1. python `"$bk\TOOLS\scripts_python\invoice_generator.py`""
Write-Host "  2. python `"$bk\TOOLS\scripts_python\morocco_tva_manager.py`""
Write-Host "  3. python `"$bk\TOOLS\scripts_python\client_ledger.py`""
Write-Host "  4. python `"$bk\TOOLS\scripts_python\morocco_is_calculator.py`""
Write-Host "  5. python `"$bk\TOOLS\scripts_python\generate_fillable_pdfs.py`""
Write-Host ""

Write-Host "▸ PDF FILLABLES (11 documents)" -ForegroundColor Yellow
Write-Host "  Dossier: $bk\MODELLES\PDF_FILLABLES\" -ForegroundColor Green
Write-Host "  Ouvrir avec: Adobe Reader / Foxit / Edge"
Write-Host ""

Write-Host "▸ AUTRES ACCÈS" -ForegroundColor Yellow
Write-Host "  Odoo:    http://localhost:8069" -ForegroundColor Green
Write-Host "  GnuCash: gnucash (démarrer menu)" -ForegroundColor Green
Write-Host "  Dossier: $bk" -ForegroundColor Green
Write-Host ""

Write-Host "Tapez le numéro du script à exécuter, ou CTRL+C pour quitter." -ForegroundColor Gray
