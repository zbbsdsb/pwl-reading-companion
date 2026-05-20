#!/usr/bin/env pwsh
# =============================================================================
# 03-categories.sh - List All Categories
# =============================================================================
# This script demonstrates how to list all available topic categories
# from the indexed Papers We Love repository.
#
# Expected Output:
#   - **machine_learning**: A curated list of classic machine learning papers.
#   - **distributed_systems**: Papers about distributed computing and systems.
#   - **databases**: Foundational database research papers.
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Categories Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if index exists
if (-not (Test-Path $IndexPath)) {
    Write-Host "[ERROR] Index not found. Please run 01-index.ps1 first." -ForegroundColor Red
    exit 1
}

Write-Host "Using index: $IndexPath" -ForegroundColor Gray
Write-Host ""

# List all categories
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "Available Topic Categories" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli categories --index "$IndexPath"
Write-Host ""

# Also show JSON output for programmatic use
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "Categories in JSON Format" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli categories --json --index "$IndexPath"
Write-Host ""

Write-Host "Categories demo completed!" -ForegroundColor Green
