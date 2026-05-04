@echo off
REM Quick start script for newbot GUI
REM Run this to start the GUI directly without installing

cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

REM Create venv if it doesn't exist
if not exist venv (
    echo Installing dependencies...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install --upgrade pip -q
    pip install requests -q
) else (
    call venv\Scripts\activate.bat
)

REM Run the GUI
echo Starting newbot GUI...
python newbot_gui.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo An error occurred. Press any key to exit.
    pause
)
