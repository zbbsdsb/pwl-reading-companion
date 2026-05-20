#!/usr/bin/env pwsh
# =============================================================================
# 05-paper-club.sh - Generate Paper Club Materials
# =============================================================================
# This script demonstrates how to generate paper club meeting materials
# including summaries and discussion questions.
#
# Note: This command uses LLM to generate content, so it may take longer
# and requires API configuration.
#
# Expected Output:
#   ## Paper Title
#   [Link]
#   ### Summary
#   Generated summary...
#   ### Discussion Questions
#   1. Question 1
#   ...
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PWL Reading Companion - Paper Club Demo" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if index exists
if (-not (Test-Path $IndexPath)) {
    Write-Host "[ERROR] Index not found. Please run 01-index.ps1 first." -ForegroundColor Red
    exit 1
}

Write-Host "Using index: $IndexPath" -ForegroundColor Gray
Write-Host ""
Write-Host "NOTE: This command uses LLM to generate summaries and questions." -ForegroundColor Magenta
Write-Host "      Make sure your LLM API is properly configured." -ForegroundColor Magenta
Write-Host ""

# Example 1: Paper club for "Attention Is All You Need"
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[1/2] Paper Club Materials" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host 'Paper: "Attention Is All You Need"' -ForegroundColor White
python -m pwl_companion.cli paper-club --paper "Attention Is All You Need" --index "$IndexPath"
Write-Host ""

# Example 2: Paper club with JSON output
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host "[2/2] Paper Club with JSON Output" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Gray
Write-Host 'Paper: "MapReduce"' -ForegroundColor White
python -m pwl_companion.cli paper-club --paper "MapReduce" --json --index "$IndexPath"
Write-Host ""

Write-Host "Paper club demo completed!" -ForegroundColor Green
