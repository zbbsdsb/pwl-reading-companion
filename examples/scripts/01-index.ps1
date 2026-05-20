#!/usr/bin/env pwsh
# =============================================================================
# 01-index.sh - Index Example Repository
# =============================================================================
# This script demonstrates how to index a local Papers We Love repository
# using the pwl-companion CLI.
#
# Expected Output:
#   {"status": "ok", "indexed_papers": 15, "categories": 3, "papers_with_pdf": 9, "repo_path": "..."}
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$TestDataPath = "$ProjectRoot/tests/fixtures/mini_pwl"
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Indexing Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "[1/2] Indexing repository: $TestDataPath" -ForegroundColor Yellow
python -m pwl_companion.cli index --repo "$TestDataPath" --index "$IndexPath" --force

$exitCode = $LASTEXITCODE

if ($exitCode -eq 0) {
    Write-Host ""
    Write-Host "[2/2] Index created successfully!" -ForegroundColor Green
    Write-Host "      Index file: $IndexPath" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "[ERROR] Indexing failed with exit code: $exitCode" -ForegroundColor Red
    exit $exitCode
}

Write-Host ""
Write-Host "To use this index in other scripts, run:" -ForegroundColor Gray
Write-Host '  python -m pwl_companion.cli search "your query" --index "$IndexPath"' -ForegroundColor Gray
