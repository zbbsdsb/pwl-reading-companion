#!/usr/bin/env pwsh
# =============================================================================
# 02-search.sh - Search Papers Example
# =============================================================================
# This script demonstrates how to search for papers in the indexed repository
# using various search queries and filters.
#
# Expected Output:
#   1. **Attention Is All You Need**
#      Year: 2017
#      Topic: machine_learning
#      ...
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Search Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if index exists
if (-not (Test-Path $IndexPath)) {
    Write-Host "[ERROR] Index not found. Please run 01-index.ps1 first." -ForegroundColor Red
    exit 1
}

Write-Host "Using index: $IndexPath" -ForegroundColor Gray
Write-Host ""

# Example 1: Search for "Transformer" papers
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[1/4] Searching for 'Transformer' papers" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli search "Transformer" --limit 3 --index "$IndexPath"
Write-Host ""

# Example 2: Search for "database" related papers
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[2/4] Searching for 'database' papers" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli search "database" --limit 3 --index "$IndexPath"
Write-Host ""

# Example 3: Search with topic filter (machine_learning)
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[3/4] Searching for 'distributed' in machine_learning topic" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli search "distributed" --topic "machine_learning" --limit 3 --index "$IndexPath"
Write-Host ""

# Example 4: JSON output for programmatic use
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[4/4] Search with JSON output" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli search "learning" --limit 2 --json --index "$IndexPath"
Write-Host ""

Write-Host "Search demo completed!" -ForegroundColor Green
