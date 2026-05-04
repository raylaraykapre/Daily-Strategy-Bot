# PowerShell build script for newbot Windows installer

$ErrorActionPreference = "Stop"
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "newbot - Build Installer" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ ERROR: Python not found" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://www.python.org" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Create virtual environment
Write-Host "[2/5] Setting up virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment and install dependencies
Write-Host "[3/5] Installing dependencies..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
pip install --upgrade pip -q
pip install pyinstaller requests -q
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Create LICENSE file
Write-Host "[4/5] Preparing build..." -ForegroundColor Yellow
if (-not (Test-Path "LICENSE.txt")) {
    @"
newbot - Daily Levels Trading Bot

This software is provided as-is for educational and trading purposes.
Always test thoroughly on testnet before using on mainnet.
By installing this software, you accept all risks associated with automated trading.
"@ | Out-File -FilePath "LICENSE.txt" -Encoding UTF8
}

# Build with PyInstaller
Write-Host "Building executable..." -ForegroundColor Yellow
Remove-Item -Path "dist", "build", "newbot.egg-info" -Recurse -Force -ErrorAction SilentlyContinue

$pyinstallerArgs = @(
    "--onedir",
    "--windowed",
    "-y",
    "--name", "newbot",
    "--icon=icon.ico",
    "--add-data", "mobile_config.json;.",
    "--add-data", "bot_state.json;.",
    "--add-data", "requirements.txt;.",
    "newbot_gui.py"
)

pyinstaller @pyinstallerArgs
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ PyInstaller build failed" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✓ Executable created" -ForegroundColor Green

# Clean up unnecessary files
Write-Host "Optimizing build..." -ForegroundColor Yellow
Remove-Item -Path "dist\newbot\tcl", "dist\newbot\tk" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -Path "dist\newbot\*.pyd" -Force -ErrorAction SilentlyContinue

# Build NSIS installer
Write-Host "[5/5] Building Windows installer..." -ForegroundColor Yellow

$nsisPath = "C:\Program Files\NSIS\makensis.exe"
if (-not (Test-Path $nsisPath)) {
    $nsisPath = "C:\Program Files (x86)\NSIS\makensis.exe"
}

if (Test-Path $nsisPath) {
    & $nsisPath /V2 installer.nsi
    if (Test-Path "newbot-installer.exe") {
        Write-Host "✓ Installer created" -ForegroundColor Green
    }
} else {
    Write-Host "⚠ NSIS not found - skipping installer creation" -ForegroundColor Yellow
    Write-Host "Install NSIS from: https://nsis.sourceforge.io" -ForegroundColor Cyan
}

# Display completion
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Build Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "FILES CREATED:" -ForegroundColor Yellow
Write-Host "  - Executable: dist\newbot\newbot.exe" -ForegroundColor Green
if (Test-Path "newbot-installer.exe") {
    Write-Host "  - Installer: newbot-installer.exe" -ForegroundColor Green
}

Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Yellow
Write-Host "  1. Test: .\dist\newbot\newbot.exe" -ForegroundColor Cyan
if (Test-Path "newbot-installer.exe") {
    Write-Host "  2. Distribute: newbot-installer.exe" -ForegroundColor Cyan
} else {
    Write-Host "  2. Copy dist\newbot folder for distribution" -ForegroundColor Cyan
}
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Read-Host "Press Enter to exit"
