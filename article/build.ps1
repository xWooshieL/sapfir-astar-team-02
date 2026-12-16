# Сборка черновика тезисов. Библиография внутри тезисы.tex, bibtex не нужен.
# Usage: .\build.ps1
#        .\build.ps1 clean

param([string]$cmd = "build")

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if ($cmd -eq "clean") {
    Get-ChildItem -File | Where-Object {
        $_.Extension -in ".aux", ".log", ".out", ".toc", ".fls", ".fdb_latexmk", ".synctex.gz"
    } | Remove-Item -Force
    Write-Host "Build artefacts cleaned."
    return
}

Write-Host "==> pdflatex (1/2)"
pdflatex -interaction=nonstopmode "тезисы.tex"
if ($LASTEXITCODE -ne 0) { Write-Error "pdflatex failed on pass 1" }
Write-Host "==> pdflatex (2/2)"
pdflatex -interaction=nonstopmode "тезисы.tex"
if ($LASTEXITCODE -ne 0) { Write-Error "pdflatex failed on pass 2" }

if (Test-Path "тезисы.pdf") {
    Write-Host "OK -> тезисы.pdf"
} else {
    Write-Error "Build failed. Inspect тезисы.log."
}
