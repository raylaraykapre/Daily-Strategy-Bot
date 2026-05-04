# Daily Levels Strategy Bot - Quick Reference

## 🎯 Strategy Overview

**Strategy:** Daily Levels with Liquidity Sweep & Break of Structure
**Timeframes:** 1-Hour (daily levels) + 5-Minute (entry signals)
**Position Size:** 85% of wallet per trade
**Leverage:** Maximum allowed per pair
**Max Positions:** Up to 3 active at a time

## 📊 Entry & Exit Rules

### Daily Levels Marking
1. Previous day's **highest high** is marked as resistance
2. Previous day's **lowest low** is marked as support

### Entry Conditions (5-Minute Chart)

**LONG Setup** - Price breaks BELOW daily low:
1. Price breaks below previous day's lowest low
2. Liquidity sweep occurs (price goes through level and returns)
3. Break of structure confirmed (lower low on 5m chart)
4. Action: Close any SHORT, then open LONG

**SHORT Setup** - Price breaks ABOVE daily high:
1. Price breaks above previous day's highest high
2. Liquidity sweep occurs (price goes through level and returns)
3. Break of structure confirmed (higher high on 5m chart)
4. Action: Close any LONG, then open SHORT

### Exit Levels (Automatic)

| Trade Type | Stop Loss | Take Profit |
|-----------|-----------|-------------|
| **LONG** | Recent swing low | Previous day high |
| **SHORT** | Recent swing high | Previous day low |

## 💰 Risk Management

### Position Sizing
- **Wallet:** 85% per position
- **Leverage:** Maximum allowed for trading pair
- **Contracts:** Calculated dynamically based on wallet + max leverage

### Example: LONG Setup

**Scenario:** BTCUSDT breaks below daily low @ $49,000
- Daily Low (Support):   $48,500
- Recent Swing Low:      $48,200
- Daily High (TP):       $51,000

```
Entry Price:        $48,900
Liquidation SL:     $48,200 (recent swing low)
Take Profit:        $51,000 (daily high)

Risk/Reward:        ~3% risk / ~4.3% reward (per position)
```

## 🔍 Liquidity Sweep Detection
The bot automatically detects when price:
1. Crosses through a daily level (high or low)
2. Comes back through the level on the other side (sweep confirmation)
3. Establishes a new swing point (break of structure)

## ⚙️ Configuration

## 🔧 Configuration

### Setup Steps

1. **Run the bot once to create config:**
```bash
python bot_mobile_lite.py
```
This creates `mobile_config.json` automatically.

2. **Edit mobile_config.json:**
```json
{
    "api_key": "your_key_here",
    "api_secret": "your_secret_here",
    "testnet": true,
    "trading_pairs": ["BTCUSDT", "ETHUSDT"],
    "position_size_percent": 35,
    "stop_loss_percent": 37,
    "take_profit_percent": 150
}
```

3. **Run the bot:**
```bash
python bot_mobile_lite.py
```

### Web Dashboard (Mobile Friendly)
```bash
python web_dashboard.py
```
Then access: http://localhost:5000

## 📋 ROI Formula (For Your Understanding)

```
For LONG Position:
  ROI% = ((current_price - entry_price) / entry_price) × leverage × 100

For SHORT Position:
  ROI% = ((entry_price - current_price) / entry_price) × leverage × 100

SL/TP Price Calculation:
  price_move = entry_price × (ROI_PERCENT / leverage / 100)
  
  LONG:   SL = entry - price_move,  TP = entry + price_move
  SHORT:  SL = entry + price_move,  TP = entry - price_move
```

## 🔍 What to Monitor

### Healthy Signs
```
✅ One position opens at a time
✅ SL/TP prices logged on entry
✅ Clear ROI percentages at triggers
✅ Positions close exactly at SL/TP levels
✅ No position flips without closing
```

### Warning Signs
```
❌ Multiple positions open simultaneously
❌ SL/TP prices seem wrong (off by 10x+)
❌ ROI% doesn't match price movement
❌ Positions never trigger at SL/TP
❌ Rapid position changes
```

## 📝 Log Examples

### Successful Entry
```
🟢 LONG SIGNAL on BTCUSDT
Opening LONG position on BTCUSDT - Qty: 262.1234 @ $50000.0000 | 37x
   ⛔ SL: $49500.0000 (1.00% price move = 37% ROI loss)
   🎯 TP: $52025.0000 (4.05% price move = 150% ROI gain)
✅ Order placed: Buy 262.1234 BTCUSDT
✅ SL/TP configured successfully for BTCUSDT
```

### Stop Loss Trigger
```
🛑 STOP LOSS TRIGGERED on BTCUSDT - ROI: -37.15%
(Entry: $50000.1234, Current: $49495.5678, Leverage: 37x, Size: 262.1234)
✅ Stop loss executed successfully on BTCUSDT
```

### Take Profit Trigger
```
🎯 TAKE PROFIT TRIGGERED on BTCUSDT - ROI: +150.25%
(Entry: $50000.1234, Current: $52026.7890, Leverage: 37x, Size: 262.1234)
✅ Take profit executed successfully on BTCUSDT
```

## ⚠️ Important Warnings

1. **High Leverage:** 37x leverage is extremely risky
   - Only use on testnet first!
   - Start with small wallet amounts
   - Test for at least 1-2 weeks before mainnet

2. **API Permissions:** Your API keys need:
   - ✅ Position/Futures trading
   - ✅ Account read access
   - ❌ Withdrawal (don't enable!)

3. **Network Issues:** Bot checks every 60 seconds
   - SL/TP are set immediately on Bybit side
   - Even if bot crashes, Bybit will honor SL/TP

4. **Position Transitions:** When switching from LONG to SHORT:
   - Old LONG is closed completely first
   - 2-second wait for confirmation
   - Then new SHORT is opened

## 🚀 Getting Started

```bash
# 1. Edit config with your API keys
nano config.py

# 2. Test on testnet
TIMEFRAME="60"  # 1 hour candles
USE_TESTNET=True

# 3. Run
python bot.py

# 4. Monitor logs
tail -f trading_bot.log

# 5. After testing, switch to mainnet
USE_TESTNET=False
```

## 📞 Troubleshooting

**Problem:** No signals detected
- ✓ Check internet connection
- ✓ Verify API credentials
- ✓ Ensure market data is fetching
- ✓ Check `TIMEFRAME = "60"` in config

**Problem:** Position doesn't close at SL/TP
- ✓ Check SL/TP prices in log
- ✓ Verify calculation: price_move = entry × (ROI% / leverage / 100)
- ✓ Ensure ENABLE_STOP_LOSS and ENABLE_TAKE_PROFIT are True

**Problem:** SL/TP prices seem wrong
- ✓ Run calculation manually: entry × (37 / 37 / 100) = 1% price move
- ✓ Check leverage is correct for the pair
- ✓ Verify ROI formula in logs

## 📚 Files

- **bot.py** - Main trading bot logic
- **bybit_client.py** - Bybit API wrapper
- **config.py** - Your settings (API keys, pairs, etc.)
- **trading_bot.log** - Bot activity log
- **STRATEGY_UPDATE.md** - Detailed technical changes
