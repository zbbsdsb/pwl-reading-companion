#!/usr/bin/env pwsh
# =============================================================================
# 04-reading-path.sh - Generate Reading Path
# =============================================================================
# This script demonstrates how to generate a personalized reading path
# for a specific topic and experience level.
#
# Expected Output:
#   Reading Path: machine_learning (Level: beginner)
#   ==================================================
#   1. **Deep Learning** ...
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Reading Path Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if index exists
if (-not (Test-Path $IndexPath)) {
    Write-Host "[ERROR] Index not found. Please run 01-index.ps1 first." -ForegroundColor Red
    exit 1
}

Write-Host "Using index: $IndexPath" -ForegroundColor Gray
Write-Host ""

# Example 1: Beginner path for machine learning
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[1/3] Beginner Reading Path for Machine Learning" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli reading-path --topic "machine_learning" --level "beginner" --count 3 --index "$IndexPath"
Write-Host ""

# Example 2: Intermediate path for distributed systems
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[2/3] Intermediate Reading Path for Distributed Systems" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli reading-path --topic "distributed_systems" --level "intermediate" --count 3 --index "$IndexPath"
Write-Host ""

# Example 3: JSON output for programmatic use
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[3/3] Reading Path with JSON Output" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
python -m pwl_companion.cli reading-path --topic "databases" --level "advanced" --count 2 --json --index "$IndexPath"
Write-Host ""

Write-Host "Reading path demo completed!" -ForegroundColor Green
