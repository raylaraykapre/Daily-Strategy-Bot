# newbot - Installation & Setup Guide

## System Requirements

- **OS:** Windows 10, Windows 11
- **Python:** 3.8 or higher (if building from source)
- **RAM:** 2GB minimum, 4GB recommended
- **Internet:** Stable connection required (critical for trading)
- **Disk:** 500MB for installation

## Quick Install (EXE Installer)

### Step 1: Download
Download `newbot-installer.exe` from the releases page.

### Step 2: Run Installer
1. Double-click `newbot-installer.exe`
2. Follow the installation wizard
3. Choose installation folder (default: `C:\Program Files\newbot`)
4. Complete the installation

### Step 3: Configure
1. Find and open `mobile_config.json` from the Start menu or installation folder
2. Edit with your favorite text editor (Notepad, VS Code, etc.)
3. Replace `YOUR_API_KEY` and `YOUR_API_SECRET` with your Bybit API credentials
4. Save the file

### Step 4: Run
1. Find "newbot" in Start menu or click desktop shortcut
2. Configure trading preferences in the GUI
3. Click "START BOT"

---

## Building from Source

### Prerequisites

1. **Install Python 3.8+**
   - Download from https://www.python.org
   - Check "Add Python to PATH" during installation

2. **Install NSIS** (optional, for installer creation)
   - Download from https://nsis.sourceforge.io
   - Follow installation wizard

3. **Get API Keys**
   - Go to https://www.bybit.com or https://testnet.bybit.com
   - Create API credentials with appropriate permissions
   - Note: Testnet and mainnet have separate API keys

### Build Steps

#### Option A: Using Batch Script (Windows Command Prompt)

```batch
cd C:\path\to\newbot
build_installer.bat
```

#### Option B: Using PowerShell

```powershell
cd C:\path\to\newbot
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\build_installer.ps1
```

#### Option C: Manual Build

```batch
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install pyinstaller requests

# Build executable
pyinstaller --onedir --windowed -y ^
    --name newbot ^
    --add-data "mobile_config.json;." ^
    --add-data "bot_state.json;." ^
    newbot_gui.py

# Build installer (requires NSIS)
"C:\Program Files\NSIS\makensis.exe" installer.nsi
```

### Output Files

- **Standalone:** `dist\newbot\newbot.exe` - Can run directly without installation
- **Installer:** `newbot-installer.exe` - Windows installer package

---

## GUI Configuration

### Main Settings

1. **API Configuration**
   - API Key: Paste your Bybit API key
   - API Secret: Paste your Bybit API secret

2. **Trading Mode**
   - Demo Mode: Simulates trades without real money
   - Testnet: Uses Bybit testnet (testing environment)
   - Uncheck for mainnet (REAL MONEY - be careful!)

3. **Timeframe**
   - Select entry signal timeframe (5-minute recommended)
   - Strategy uses 1-hour daily levels automatically

4. **Position Size**
   - % of wallet per trade (default: 85%)
   - Higher = more aggressive but riskier

5. **Risk Management**
   - Stop Loss %: ROI loss to trigger auto-close
   - Take Profit %: ROI gain to trigger auto-close

6. **Trading Pairs**
   - Select which pairs to trade (multi-select available)
   - At least one pair required

7. **Leverage**
   - Set leverage for selected pairs
   - Higher leverage = higher risk
   - Recommended: 2-10x for beginners

### Controls

- **START BOT**: Begins trading with current settings
- **STOP BOT**: Immediately stops trading (safe)
- **Save Config**: Saves all settings to mobile_config.json
- **Clear Logs**: Clears activity log display

---

## Testing Workflow

### Phase 1: Configuration Testing

1. Run in **DEMO MODE** with **TESTNET** enabled
2. Select a few pairs (start with BTCUSDT, ETHUSDT)
3. Set small position size (10-20%)
4. Let it run for 1-2 hours
5. Check logs for any errors

### Phase 2: Strategy Testing  

1. Let bot run for 24-48 hours in demo mode
2. Monitor activity log for signal frequency
3. Check position openings/closings
4. Verify stop loss and take profit calculations
5. Adjust parameters if needed

### Phase 3: Paper Trading (Testnet)

1. Switch to **TESTNET** mode
2. Use testnet API keys and small position sizes
3. Run for several days
4. Monitor performance metrics
5. Verify all functions work correctly

### Phase 4: Live Trading (MAINNET)

1. Only after successful testing above
2. **Start with MINIMUM position size**
3. Start with 1-2 pairs only
4. Monitor constantly for first 24 hours
5. Gradually increase complexity

---

## Configuration File (mobile_config.json)

```json
{
    "api_key": "YOUR_API_KEY",
    "api_secret": "YOUR_API_SECRET",
    "testnet": true,
    "demo": false,
    "position_size_percent": 85,
    "timeframe": "300",
    "stop_loss_percent": 37,
    "enable_stop_loss": true,
    "take_profit_percent": 150,
    "enable_take_profit": true,
    "check_interval": 60,
    "trading_pairs": ["BTCUSDT", "ETHUSDT"],
    "leverage": {
        "BTCUSDT": 10,
        "ETHUSDT": 10
    }
}
```

### Parameters Explained

| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| position_size_percent | 85 | 5-100 | % of wallet per position |
| timeframe | 300 | 60-1440 | Candle timeframe (seconds) |
| stop_loss_percent | 37 | 5-100 | ROI % to trigger stop loss |
| take_profit_percent | 150 | 10-500 | ROI % to trigger take profit |
| check_interval | 60 | 5-300 | Seconds between signal checks |

---

## Troubleshooting

### Bot won't start
- Verify API keys are correct
- Check internet connection
- Try testnet first
- Check logs for error messages

### Getting "Invalid API Keys" error
- Confirm keys are from correct environment (testnet vs mainnet)
- Verify API key permissions allow trading
- Check for extra spaces in key/secret

### No signals/trades
- Verify trading pairs are selected
- Check market conditions - strategy requires specific setups
- Increase monitoring time - signals may be infrequent
- Enable demo mode to test signal generation

### High latency/lag
- Close other applications
- Check internet speed
- Consider running on VPS for 24/7 operation
- Reduce check_interval if acceptable

### Bot stops unexpectedly
- Check logs for error messages
- Verify API still has funds for trading
- Check for connectivity issues
- Restart bot

---

## Support & Safety Tips

### Essential Safety Measures

1. **Always Test First**
   - Demo mode → Testnet → Small mainnet position

2. **Keep Backups**
   - Backup your mobile_config.json
   - Save your API keys securely

3. **Monitor Actively**
   - Check logs regularly
   - Watch position openings
   - Verify stops are working

4. **Have an Emergency Plan**
   - Know where STOP button is
   - Have time to manually close positions
   - Keep charts open to verify entries

5. **Risk Management**
   - Never risk more than you can afford to lose
   - Start with minimum position sizes
   - Increase gradually after proven success

### Logs Location

- **Bot Log:** `%APPDATA%\TwinRangeFilterBot\bot.log`
- **Config:** `mobile_config.json` (in installation folder)

---

## Uninstalling

1. Open Control Panel → Programs → Programs and Features
2. Find "newbot - Daily Levels Trading Bot"
3. Click Uninstall
4. Follow the uninstall wizard
5. Manually delete config files if you want

---

## FAQ

**Q: Can I run multiple instances?**
A: Not recommended - they'll interfere with each other's positions

**Q: What if my computer crashes?**
A: Positions remain open on Bybit. Bot will resume management when restarted.

**Q: Is this official?**
A: This is a third-party bot. Not affiliated with Bybit.

**Q: Can I modify the strategy?**
A: Yes! Source code is included. Edit daily_levels_strategy.py

**Q: How do I update?**
A: Download and run the latest installer. Your config will be preserved.

---

**Remember: Trade at your own risk. Start small and test thoroughly.**
