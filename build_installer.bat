@echo off
REM Build script for newbot Windows installer
REM This script compiles the GUI and creates an installable .exe

setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ========================================
echo newbot - Build Installer
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

echo [2/5] Installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip -q
pip install pyinstaller requests -q
echo Dependencies installed

echo [3/5] Creating LICENSE.txt...
if not exist LICENSE.txt (
    (
        echo newbot - Daily Levels Trading Bot
        echo.
        echo This software is provided as-is for educational and trading purposes.
        echo Always test thoroughly on testnet before using on mainnet.
        echo By installing this software, you accept all risks associated with automated trading.
    ) > LICENSE.txt
)

echo [4/5] Building executable with PyInstaller...
rmdir /s /q dist build newbot.egg-info >nul 2>&1
pyinstaller --onedir --windowed -y ^
    --name newbot ^
    --add-data "mobile_config.json;." ^
    --add-data "bot_state.json;." ^
    --add-data "requirements.txt;." ^
    newbot_gui.py

if errorlevel 1 (
    echo ERROR: PyInstaller build failed
    pause
    exit /b 1
)

echo Removing unnecessary files...
rmdir /s /q dist\newbot\tcl >nul 2>&1
rmdir /s /q dist\newbot\tk >nul 2>&1
del /q dist\newbot\*.pyd >nul 2>&1

echo [5/5] Building Windows installer with NSIS...

REM Check if NSIS is installed
if not exist "C:\Program Files\NSIS\makensis.exe" (
    if not exist "C:\Program Files (x86)\NSIS\makensis.exe" (
        echo WARNING: NSIS not found. Installing standalone executable only.
        echo To create installer, install NSIS from: https://nsis.sourceforge.io
        goto skip_nsis
    )
)

"C:\Program Files\NSIS\makensis.exe" /V2 installer.nsi >nul 2>&1
if exist "C:\Program Files (x86)\NSIS\makensis.exe" (
    "C:\Program Files (x86)\NSIS\makensis.exe" /V2 installer.nsi >nul 2>&1
)

if exist newbot-installer.exe (
    echo ✓ Installer created: newbot-installer.exe
) else (
    echo WARNING: NSIS installer not created (NSIS not installed)
)

:skip_nsis

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo FILES CREATED:
echo   - Executable: dist\newbot\newbot.exe
if exist newbot-installer.exe (
    echo   - Installer: newbot-installer.exe
)
echo.
echo NEXT STEPS:
echo   1. Test the executable: dist\newbot\newbot.exe
echo.
if exist newbot-installer.exe (
    echo   2. Run the installer: newbot-installer.exe
) else (
    echo   2. Manual distribution: Copy dist\newbot folder to distribution
    echo      OR install NSIS to create installer (.exe)
)
echo.
echo ========================================
echo.
pause
