#!/usr/bin/env pwsh
# =============================================================================
# demo.sh - One-Click Demo Script
# =============================================================================
# This script runs all the example demonstrations in sequence,
# providing a complete overview of the pwl-reading-companion functionality.
#
# Usage:
#   ./demo.sh
#
# This will:
#   1. Index the test repository
#   2. Search for papers
#   3. List all categories
#   4. Generate reading paths
#   5. Create paper club materials
#   6. Export various formats
# =============================================================================

# Change to project root directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
Set-Location $ProjectRoot

# Define paths
$IndexPath = "$ProjectRoot/examples/outputs/pwl_index.json"

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                                ║" -ForegroundColor Cyan
Write-Host "║     PWL Reading Companion - Complete Demo                       ║" -ForegroundColor Cyan
Write-Host "║     AI-powered reading companion for Papers We Love            ║" -ForegroundColor Cyan
Write-Host "║                                                                ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Pause for dramatic effect
Start-Sleep -Milliseconds 500

# Step 1: Index Repository
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 1: Indexing Test Repository" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/01-index.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "[FATAL] Indexing failed. Cannot continue demo." -ForegroundColor Red
    exit 1
}
Write-Host ""

Start-Sleep -Milliseconds 300

# Step 2: Search Papers
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 2: Searching Papers" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/02-search.ps1"
Write-Host ""

Start-Sleep -Milliseconds 300

# Step 3: List Categories
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 3: Listing Categories" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/03-categories.ps1"
Write-Host ""

Start-Sleep -Milliseconds 300

# Step 4: Generate Reading Path
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 4: Generating Reading Paths" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/04-reading-path.ps1"
Write-Host ""

Start-Sleep -Milliseconds 300

# Step 5: Paper Club Materials
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 5: Creating Paper Club Materials" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/05-paper-club.ps1"
Write-Host ""

Start-Sleep -Milliseconds 300

# Step 6: Export Examples
Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host " STEP 6: Exporting Results" -ForegroundColor Magenta
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Magenta
Write-Host ""
& "$ScriptDir/06-export.ps1"
Write-Host ""

# Final Summary
Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                     Demo Complete!                             ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""
Write-Host "Generated output files:" -ForegroundColor Yellow
Get-ChildItem "$ProjectRoot/examples/outputs" -File | ForEach-Object {
    Write-Host "  • $($_.Name)" -ForegroundColor Green
}
Write-Host ""
Write-Host "To clean up outputs, run:" -ForegroundColor Gray
Write-Host "  Remove-Item '$ProjectRoot/examples/outputs/*'" -ForegroundColor Gray
Write-Host ""
Write-Host "For more information, see:" -ForegroundColor Gray
Write-Host "  examples/README.md" -ForegroundColor Gray
Write-Host ""
