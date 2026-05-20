#!/usr/bin/env pwsh
# =============================================================================
# 06-export.sh - Export Functionality Examples
# =============================================================================
# This script demonstrates various export functionalities including
# JSON, Markdown, reading path, and paper club agenda exports.
#
# Expected Output:
#   {"status": "ok", "exported": 5, "file": "outputs/search_results.json"}
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"
$OutputsDir = "$ProjectRoot/examples/outputs"

# Ensure outputs directory exists
if (-not (Test-Path $OutputsDir)) {
    New-Item -ItemType Directory -Path $OutputsDir -Force | Out-Null
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Export Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if index exists
if (-not (Test-Path $IndexPath)) {
    Write-Host "[ERROR] Index not found. Please run 01-index.ps1 first." -ForegroundColor Red
    exit 1
}

Write-Host "Using index: $IndexPath" -ForegroundColor Gray
Write-Host "Output directory: $OutputsDir" -ForegroundColor Gray
Write-Host ""

# Example 1: Export search results to JSON
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[1/4] Export Search Results to JSON" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
$JsonOutput = "$OutputsDir/search_results.json"
python -m pwl_companion.cli export json "learning" --limit 5 --output "$JsonOutput" --index "$IndexPath"
Write-Host ""

# Example 2: Export papers by topic to Markdown
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[2/4] Export Papers by Topic to Markdown" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
$MdOutput = "$OutputsDir/machine_learning_papers.md"
python -m pwl_companion.cli export markdown --topic "machine_learning" --limit 5 --output "$MdOutput" --index "$IndexPath"
Write-Host ""

# Example 3: Export reading path to file
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[3/4] Export Reading Path" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
$PathOutput = "$OutputsDir/distributed_systems_path.json"
python -m pwl_companion.cli export reading-path --topic "distributed_systems" --level "intermediate" --count 3 --output "$PathOutput" --index "$IndexPath"
Write-Host ""

# Example 4: Export paper club agenda to file
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[4/4] Export Paper Club Agenda" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
$ClubOutput = "$OutputsDir/paper_club_agenda.md"
python -m pwl_companion.cli export paper-club --paper "Attention Is All You Need" --output "$ClubOutput" --index "$IndexPath"
Write-Host ""

# Show summary of exported files
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "Exported Files Summary" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
Get-ChildItem "$OutputsDir" -File | ForEach-Object {
    Write-Host "  - $($_.Name) ($([math]::Round($_.Length / 1KB, 2)) KB)" -ForegroundColor Green
}
Write-Host ""

Write-Host "Export demo completed!" -ForegroundColor Green
