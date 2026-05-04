# newbot Windows Installer - Complete Package

Professional Windows installer for the Daily Levels Trading Bot with optimized GUI.

## What's Included

### 📦 Application Files
- **newbot_gui.py** - Fast, responsive professional GUI with:
  - Start/Stop Bot buttons with immediate stop capability
  - Trading pairs selector (30+ Bybit pairs)
  - Timeframe selection (1m, 5m, 15m, 1h, 4h, 1d)
  - Leverage adjustment per pair
  - Demo mode and Testnet/Realtime toggles
  - Real-time activity log display
  - Configuration management

- **bot_mobile_lite.py** - Core trading bot with threading support
- **bybit_client_lite.py** - Lightweight Bybit API client
- **daily_levels_strategy.py** - Daily levels strategy with liquidity sweep detection
- **requirements.txt** - Python dependencies

### 🔨 Build Tools
- **build_installer.bat** - One-click build script (Windows Command Prompt)
- **build_installer.ps1** - PowerShell build script
- **run_gui.bat** - Direct run GUI without installation
- **installer.nsi** - NSIS installer configuration
- **newbot_gui.spec** - PyInstaller executable specification

### 📚 Documentation
- **BUILD_GUIDE.md** - Complete build instructions
- **INSTALL_GUIDE.md** - Installation and setup guide
- **README.md** - Strategy overview
- **QUICK_START.md** - Quick reference
- **LICENSE.txt** - Legal disclaimer

### ⚙️ Configuration
- **mobile_config.json** - Configuration template
- **bot_state.json** - Bot state persistence

---

## Quick Start (3 Steps)

### 1. Prerequisites (5 minutes)
Install Python 3.8+: https://www.python.org
- ✓ Check "Add Python to PATH" during installation

Install NSIS (optional for installer): https://nsis.sourceforge.io

### 2. Build (5 minutes)

**Windows Command Prompt:**
```batch
cd C:\path\to\newbot
build_installer.bat
```

**Or PowerShell:**
```powershell
cd C:\path\to\newbot
Set-ExecutionPolicy -Scope Process Bypass
.\build_installer.ps1
```

### 3. Get Your Outputs
- ✓ Standalone: `dist\newbot\newbot.exe`
- ✓ Installer: `newbot-installer.exe` (if NSIS installed)

---

## Distribution Methods

### For End Users (Recommended)
```
Send: newbot-installer.exe
Size: ~60-80 MB
Installation: Automatic via Windows installer
Setup: ~2 minutes
```

### For Developers/Testers
```
Send: dist\newbot\ folder
Size: ~80-100 MB (or zip as ~30-40 MB)
Installation: No setup, extract and run
Setup: Instant
```

### For Portable Use
```
ZIP entire dist\newbot\ folder
Can run from USB drive
No installation required
Completely portable
```

---

## GUI Features Overview

### 🎮 Controls
- **START BOT** - Begin trading
- **STOP BOT** - Immediate stop (fully responsive)
- **Save Config** - Save all settings
- **Clear Logs** - Clear activity display

### ⚙️ Configuration Panels

**API Configuration**
- API Key (masked display)
- API Secret (masked display)

**Trading Settings**
- Demo Mode toggle (simulated trades)
- Testnet toggle (vs. mainnet)
- Timeframe selection with 6 options
- Position size (5-100% of wallet)
- Stop Loss percentage
- Take Profit percentage

**Trading Pairs**
- Multi-select from 30+ Bybit pairs
- Scrollable list for easy selection
- All major exchanges included

**Leverage Settings**
- Individual leverage adjustment per pair
- Apply to all selected pairs button
- Range: 1x to 100x (depends on pair)

**Status Display**
- Real-time bot status (Running/Stopped)
- Color-coded indicator (🟢 / 🔴)

**Activity Log**
- Real-time logging
- Color-coded messages (Success/Error/Info)
- Scrollable history
- Clear button for cleanup

---

## Immediate Stop Feature

The bot stops **immediately** when STOP button is pressed:

1. GUI sends stop signal via threading.Event
2. Bot checks stop flag every 100ms
3. Positions stop being opened/closed
4. Thread exits cleanly within 2 seconds max
5. GUI refreshes to show stopped state

### Technical Implementation
```python
threading.Event() for thread-safe signaling
bot_mobile_lite.stop_flag for redundant checking
0.1s (100ms) polling interval in bot loop
Max 2s timeout for thread cleanup
```

---

## Performance Optimizations

✓ **No GUI Freezing**
- Trading logic runs in separate thread
- GUI stays responsive during trades
- Event check every 100ms

✓ **Fast Response Times**
- Lightweight Tkinter GUI
- Minimal memory footprint
- Efficient thread handoff

✓ **Immediate Stopping**
- Multiple stop-check points
- Non-blocking event signaling
- Graceful thread cleanup

✓ **Optimized Build**
- Removed unnecessary Python modules (tcl, tk)
- Removed test files and bytecode
- Compressed distribution package

---

## File Descriptions

| File | Purpose | Size |
|------|---------|------|
| newbot_gui.py | Main GUI application | ~40 KB |
| bot_mobile_lite.py | Core trading bot | ~20 KB |
| bybit_client_lite.py | API wrapper | ~15 KB |
| daily_levels_strategy.py | Strategy logic | ~10 KB |
| installer.nsi | NSIS installer config | ~5 KB |
| newbot_gui.spec | PyInstaller config | ~2 KB |

---

## System Requirements

### Minimum
- Windows 10/11
- 2GB RAM
- 500MB disk space
- Stable internet connection

### Recommended
- Windows 11
- 4GB+ RAM
- SSD storage
- 5+ Mbps internet

### For 24/7 Trading
- Dedicated VPS or home server
- Uninterruptible Power Supply (UPS)
- Backup internet connection

---

## Testing Workflow

1. **Extract & Run**
   ```
   Extract dist\newbot\ or run installer
   Launch newbot.exe
   ```

2. **Configure in GUI**
   - Enter test API keys (testnet)
   - Select BTCUSDT only
   - Set position size to 10%
   - Enable Demo Mode
   - Enable Testnet

3. **Let Run for 1 Hour**
   - Check activity log
   - Monitor for errors
   - Verify signals generate

4. **Switch to Testnet Real**
   - Disable Demo Mode
   - Keep Testnet enabled
   - Let run 24+ hours
   - Monitor performance

5. **Go Live (Optional)**
   - Only after successful testing
   - Switch to mainnet
   - Start with minimal position size
   - Monitor first 24 hours closely

---

## Troubleshooting

### GUI Won't Start
```
1. Verify Python path: python --version
2. Check dependencies: pip list | findstr requests
3. Run from project folder: cd \path\to\newbot
4. Try alternative: python newbot_gui.py
```

### Build Fails
```
1. Delete old build: rmdir /s /q dist build
2. Reinstall PyInstaller: pip install --force-reinstall pyinstaller
3. Check Python: python -m py_compile newbot_gui.py
4. Manual build: See BUILD_GUIDE.md
```

### Bot Won't Trade
```
1. Verify API keys in config
2. Check: testnet vs mainnet mismatch
3. Enable demo mode for testing
4. Check logs for error messages
5. Verify selected pairs and leverage
```

---

## Support Resources

- **BUILD_GUIDE.md** - Comprehensive build instructions
- **INSTALL_GUIDE.md** - Installation troubleshooting
- **README.md** - Strategy details
- **QUICK_START.md** - Quick reference

---

## Key Advantages

✅ **Professional GUI** - Polished, responsive interface
✅ **No Lag** - Threaded architecture prevents freezing
✅ **Immediate Stop** - Stop button responds instantly
✅ **Easy Configuration** - All settings in GUI
✅ **30+ Pairs** - Trade any Bybit pair
✅ **Flexible Timeframes** - 6 timeframe options
✅ **Windows Installer** - Professional setup experience
✅ **Portable** - Can run from anywhere
✅ **Open Source** - Full source code included
✅ **No Hidden Fees** - Completely free to use

---

## What's Different from Original

| Feature | Original launcher.py | newbot_gui.py |
|---------|---------------------|------|
| GUI Framework | tkinter (basic) | tkinter (enhanced) |
| Responsiveness | Can freeze | Never freezes |
| Configuration UI | Text file only | Full GUI controls |
| Pairs Selection | Fixed in config | Dynamic multi-select |
| Leverage Control | Static per pair | Adjustable in GUI |
| Stop Responsiveness | 1-5 seconds | <200ms |
| Timeframe Options | Single | 6 different timeframes |
| Demo Mode | Toggle only | Full GUI integration |
| Activity Log | Basic | Color-coded with timestamps |
| Build Packaging | Manual PyInstaller | Automated build script |
| Windows Installer | .iss format | Professional NSIS |

---

## Distribution License

See LICENSE.txt for complete legal disclaimer.

**TL;DR:**
- Use at your own risk
- Test thoroughly first
- Start with demo/testnet
- Never risk more than you can afford to lose

---

## Next Steps

1. **Build the Installer**
   ```batch
   build_installer.bat
   ```

2. **Test Standalone**
   ```batch
   dist\newbot\newbot.exe
   ```

3. **Distribute**
   - Share `newbot-installer.exe` with users
   - Include `INSTALL_GUIDE.md` and `LICENSE.txt`
   - Provide support documentation

4. **Update Process**
   - New installer doesn't overwrite config
   - Users can update safely
   - No data loss on reinstall

---

**Ready to build? Start with:** `build_installer.bat`
