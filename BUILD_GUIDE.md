# Building newbot Windows Installer

Complete guide to build the Windows installer and executable.

## Prerequisites

### Required
- **Python 3.8+** - https://www.python.org (check "Add to PATH")
- **Windows 10/11** - Required for building

### Optional but Recommended
- **NSIS 3.0+** - For creating the installer .exe
  - Download: https://nsis.sourceforge.io
  - Installation creates `C:\Program Files\NSIS\makensis.exe`
- **Visual Studio Code** - For editing files (optional)

## Quick Build (5 minutes)

### Method 1: Batch Script (Easiest)

```batch
# Open Command Prompt (cmd.exe)
cd C:\path\to\newbot
build_installer.bat
```

The script will:
1. Create Python virtual environment
2. Install dependencies
3. Build executable with PyInstaller
4. Create installer with NSIS (if installed)
5. Return `dist\newbot\newbot.exe` and optionally `newbot-installer.exe`

### Method 2: PowerShell Script

```powershell
# Open PowerShell
cd C:\path\to\newbot
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\build_installer.ps1
```

## Manual Build (Detailed Steps)

### Step 1: Setup Python Environment

```batch
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install required packages
pip install pyinstaller requests
```

### Step 2: Build Executable

```batch
# From project root directory with venv activated
pyinstaller --onedir --windowed -y ^
    --name newbot ^
    --add-data "mobile_config.json;." ^
    --add-data "bot_state.json;." ^
    --add-data "requirements.txt;." ^
    newbot_gui.py
```

This creates `dist\newbot\newbot.exe`

### Step 3: Optimize Build (Optional)

```batch
# Remove unnecessary files to reduce size
rmdir /s /q dist\newbot\tcl
rmdir /s /q dist\newbot\tk
del /q dist\newbot\*.pyd
```

### Step 4: Create Windows Installer (Optional)

Requires NSIS to be installed.

```batch
# Build with NSIS
"C:\Program Files\NSIS\makensis.exe" installer.nsi

# Or if in Program Files (x86)
"C:\Program Files (x86)\NSIS\makensis.exe" installer.nsi
```

Creates `newbot-installer.exe`

## Understanding the Build Outputs

### `dist\newbot\newbot.exe`
- **Type:** Standalone executable
- **Size:** ~80-100 MB
- **Distribution:** Can copy entire `dist\newbot` folder
- **Installation:** No setup required, run directly
- **For:** Development, testing, portable distribution

### `newbot-installer.exe`
- **Type:** Windows installer package
- **Size:** ~60-80 MB (smaller than extracted)
- **Distribution:** Single .exe file
- **Installation:** Creates Start Menu shortcuts, desktop shortcut, registry entries
- **Uninstall:** Via Control Panel > Programs and Features
- **For:** End users, professional distribution

## Project Structure

```
newbot/
├── newbot_gui.py                 # Main GUI application
├── bot_mobile_lite.py            # Trading bot logic
├── bybit_client_lite.py          # Bybit API wrapper
├── daily_levels_strategy.py      # Trading strategy
│
├── build_installer.bat           # Build script (batch)
├── build_installer.ps1           # Build script (PowerShell)
├── run_gui.bat                   # Direct run without build
│
├── installer.nsi                 # NSIS installer script
├── newbot_gui.spec               # PyInstaller spec file
│
├── mobile_config.json            # Configuration template
├── bot_state.json                # Bot state file
│
├── README.md                     # Strategy overview
├── QUICK_START.md                # Quick reference
├── INSTALL_GUIDE.md              # Installation guide
├── BUILD_GUIDE.md                # This file
├── LICENSE.txt                   # Legal disclaimer
│
└── dist/                         # Output directory
    └── newbot/
        ├── newbot.exe            # Main executable
        ├── python*.dll           # Python runtime
        └── ...                   # Dependencies
```

## Troubleshooting Build Issues

### "Python not found"
- Solution: Install Python from https://www.python.org
- Check: Add Python to PATH during installation
- Verify: `python --version` in Command Prompt

### "PyInstaller command not found"
- Solution: Make sure venv is activated
- Windows: Run `venv\Scripts\activate`
- Verify: `pip list` should show pyinstaller

### "NSIS not found"
- Solution: Install NSIS from https://nsis.sourceforge.io
- Path should be: `C:\Program Files\NSIS\makensis.exe`
- If in Program Files (x86): Use that path instead
- Alternative: Build only executable (skip .nsi part)

### "dist\newbot already exists"
- Solution: Delete existing dist and build folders
- Command: `rmdir /s /q dist build`

### "FileNotFoundError: mobile_config.json"
- Solution: Ensure running from project root directory
- Verify all required files exist:
  - `mobile_config.json`
  - `bot_state.json`
  - `newbot_gui.py`

## Size Optimization

### Before Optimization
- Standalone: ~200-250 MB
- Installer: ~120-150 MB

### After Optimization
- Standalone: ~80-100 MB
- Installer: ~60-80 MB

Remove from `dist\newbot\`:
```batch
rmdir /s /q tcl tk  
del *.pyd
del *_test.* 
del *.pyc
```

## Version Updates

When updating the version:

1. Update `newbot_gui.py` title
2. Update `installer.nsi` version info
3. Update `README.md` version
4. Update `build_installer.bat` comments
5. Increment version in PyInstaller spec if needed

## Distribution Checklist

Before distributing, verify:

- [ ] Tested on clean Windows machine
- [ ] All dependencies included
- [ ] Configuration file included
- [ ] License and guides included
- [ ] Shortcuts work correctly
- [ ] Uninstall works cleanly
- [ ] No temporary files in dist
- [ ] Installer file is signed (optional)
- [ ] README has clear instructions
- [ ] LICENSE is visible to user

## Advanced: Code Signing

For professional distribution, sign the executable:

```batch
# Requires code signing certificate
signtool sign /f mycert.pfx /p password /t http://timestamp.server.com newbot-installer.exe
```

## Testing the Build

### Test 1: Standalone Version
```batch
dist\newbot\newbot.exe
```

### Test 2: Installer Version
```batch
# Run installer
newbot-installer.exe

# Verify shortcuts created
# Verify in Control Panel > Programs and Features
# Test uninstall
```

### Test 3: Configuration
```batch
# Edit mobile_config.json in installation folder
# Verify it loads in GUI
# Test all settings controls
```

## Creating Releases

For GitHub/public distribution:

1. Build both versions
2. Create release folder:
   ```
   newbot-v1.0.0/
   ├── newbot-installer.exe
   ├── README.md
   ├── INSTALL_GUIDE.md
   └── LICENSE.txt
   ```
3. Zip and upload
4. Tag release in git

## Performance Notes

Build times on typical hardware:
- PyInstaller: 30-60 seconds
- NSIS Installer: 10-20 seconds
- Total: ~2-3 minutes

If slow:
- Check disk space
- Close antivirus temporarily
- Use SSD for faster disk I/O
- Reduce number of packages

---

**For questions or issues, refer to INSTALL_GUIDE.md or check logs.**
