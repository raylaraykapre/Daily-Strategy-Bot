# newbot - Quick Start (5 Minute Setup)

## Step 1: Install Python (2 min)

**Download & Install:**
1. Go to https://www.python.org
2. Click "Downloads" → Latest Python 3.x
3. Run installer
4. ✓ **IMPORTANT:** Check "Add Python to PATH"
5. Click "Install Now"

**Verify:**
```batch
python --version
```

---

## Step 2: Build the Installer (3 min)

**Option A: Command Prompt (Easiest)**
```batch
cd C:\path\to\newbot
build_installer.bat
```

**Option B: PowerShell**
```powershell
cd C:\path\to\newbot
. .\build_installer.ps1
```

**Option C: Direct Run (No Build)**
```batch
cd C:\path\to\newbot
run_gui.bat
```

---

## Step 3: Get Your Executable

**After build completes, you'll have:**

✓ **dist\newbot\newbot.exe** - Ready to use immediately

OR

✓ **newbot-installer.exe** - Professional Windows installer (if NSIS installed)

---

## Step 4: First Run

### Option 1: Direct Start (No Installation)
```batch
dist\newbot\newbot.exe
```

### Option 2: Install for All Users
```batch
newbot-installer.exe
# Follow installer wizard
# Creates Start Menu shortcuts
# Can uninstall via Control Panel
```

---

## Step 5: Configure

1. **Get Bybit API Keys**
   - Go to https://testnet.bybit.com (for testing)
   - Create API keys with trading permissions

2. **Enter Keys in GUI**
   - Paste API Key
   - Paste API Secret

3. **Configure Settings**
   - Select trading pairs (start with BTCUSDT)
   - Set timeframe (5 min recommended)
   - Adjust leverage (10x for beginners)
   - Enable "Demo Mode" and "Testnet"

4. **Click "Save Config"**

---

## Step 6: Test Run

```
1. Click "START BOT"
2. Watch activity log for signals
3. Let run for 10+ minutes
4. Click "STOP BOT" when done
5. Review logs for any errors
```

---

## You're Ready!

### Next Phases:

1. **Test 1-2 hours** in DEMO + TESTNET mode
2. **Test 24+ hours** in real TESTNET (no demo)
3. **Go live** with MINI position size (1-2% of wallet)

---

## Files Created

```
✓ newbot_gui.py              - Professional GUI application
✓ installer.nsi              - Windows installer script
✓ build_installer.bat        - One-click build
✓ build_installer.ps1        - PowerShell build
✓ newbot_gui.spec            - PyInstaller config
✓ run_gui.bat                - Quick start script
✓ BUILD_GUIDE.md             - Full build instructions
✓ INSTALL_GUIDE.md           - Installation help
✓ INSTALLER_SUMMARY.md       - What you got
```

---

## GUI Overview

### Main Buttons
```
▶ START BOT      - Begin trading
⏹ STOP BOT       - Stop immediately (responds in <200ms)
Save Config      - Save all settings
Clear Logs       - Clear activity display
```

### Configuration Panels
```
API Keys         - Enter your Bybit keys
Trading Mode     - Demo/Testnet toggles
Timeframe        - Choose entry timeframe (5m recommended)
Position Size    - % of wallet per trade (default 85%)
Risk Settings    - Stop Loss & Take Profit % 
Trading Pairs    - Select which pairs to trade (multi-select)
Leverage         - Set leverage per pair individually
```

### Status
```
🟢 RUNNING       - Bot is active and monitoring
🔴 STOPPED       - Bot is inactive
```

### Activity Log
- Real-time updates
- Color-coded: Green (success), Red (error), Black (info)
- Scrollable history
- Timestamps on all messages

---

## Important Features

### ✅ No Lag - GUI Never Freezes
- Trading logic in separate thread
- UI responds instantly to clicks
- Smooth scrolling in log

### ✅ Immediate Stop - No Delays
- Stop button responds in <200ms
- Bot halts within 2 seconds max
- Safe thread shutdown

### ✅ 30+ Trading Pairs
```
BTCUSDT, ETHUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, ZECUSDT,
BNBUSDT, ADAUSDT, LINKUSDT, AVAXUSDT, MATICUSDT, UNIUSDT,
LTCUSDT, BCHUSDT, VETUSDT, DOTUSDT, TRXUSDT, XLMUSDT,
ATOMUSDT, GMXUSDT, ARBUSDT, OPUSDT, APTUSDT, SUIUSDT,
BLURUSDT, STXUSDT, ORDIUSDT, INJUSDT, HYPEUSDT, FARTCOINUSDT
```

### ✅ 6 Timeframe Options
```
1 minute, 5 minutes, 15 minutes, 1 hour, 4 hours, 1 day
```

### ✅ Full Leverage Control
```
Adjust per trading pair
Range: 1x to 100x (depends on pair)
Apply individually or to all at once
```

---

## Config File (mobile_config.json)

Located: Same folder as newbot.exe

```json
{
    "api_key": "YOUR_API_KEY",
    "api_secret": "YOUR_API_SECRET",
    "testnet": true,           // true for testnet, false for live
    "demo": true,              // true for demo (simulated), false for real
    "position_size_percent": 85,
    "trading_pairs": ["BTCUSDT", "ETHUSDT"],
    "leverage": {"BTCUSDT": 10, "ETHUSDT": 10},
    "timeframe": "300",        // 300 = 5 minutes
    "stop_loss_percent": 37,
    "take_profit_percent": 150
}
```

---

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| Python not found | Install from python.org, check "Add to PATH" |
| Build fails | Delete `dist/` and `build/` folders, try again |
| GUI won't open | Run `python newbot_gui.py` directly |
| Bot won't trade | Check API keys, enable testnet/demo |
| Installer not created | NSIS not installed (run executable only) |
| Logs not showing | Click "Clear Logs" then "Start Bot" |

---

## Key Reminders

⚠️ **ALWAYS:**
- ✓ Test on testnet first
- ✓ Start with demo mode
- ✓ Use small position sizes initially
- ✓ Monitor logs actively
- ✓ Keep API keys secret
- ✓ Have internet backup (RDP, phone hotspot)

❌ **NEVER:**
- Risk more than you can afford to lose
- Trade immediately without understanding strategy
- Leave bot unattended permanently
- Use mainnet before extensive testing
- Share your config file

---

## Support

📖 **Full Guides:**
- BUILD_GUIDE.md - Complete build instructions
- INSTALL_GUIDE.md - Installation troubleshooting
- README.md - Strategy explanation
- QUICK_START.md - Quick reference

📋 **In This Package:**
- LICENSE.txt - Legal disclaimer
- INSTALLER_SUMMARY.md - Complete feature overview

---

## What's Next?

1. **First Time:**
   ```
   build_installer.bat
   dist\newbot\newbot.exe
   Configure with testnet keys
   Enable demo + testnet
   ```

2. **Testing:**
   ```
   Run 1-2 hours in demo mode
   Run 24+ hours in testnet
   Monitor logs and trades
   ```

3. **Going Live:**
   ```
   Disable demo mode
   Switch to mainnet (BE CAREFUL!)
   Start with MINIMUM position size
   Monitor constantly first 24 hours
   ```

---

**Ready? Run:** `build_installer.bat`

**Questions? Read:** `BUILD_GUIDE.md` or `INSTALL_GUIDE.md`
