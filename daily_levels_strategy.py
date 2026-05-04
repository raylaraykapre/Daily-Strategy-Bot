"""
Daily Levels Strategy with Liquidity Sweep and Break of Structure
Marks previous day high/low on 1h chart, then trades breaks on 5m chart
"""

def get_swing_high_low(candles, lookback=20):
    """
    Find recent swing high and low for break of structure detection
    """
    if len(candles) < lookback:
        return None, None
    
    recent = candles[-lookback:]
    highs = [float(c[2]) for c in recent]  # High price
    lows = [float(c[3]) for c in recent]   # Low price
    
    swing_high = max(highs)
    swing_low = min(lows)
    
    return swing_high, swing_low


def detect_liquidity_sweep(candles, level, lookback=5):
    """
    Detect if price has swept through the level and come back
    Sweep = price touches level, comes back through it, showing sweep of liquidity
    """
    if len(candles) < lookback:
        return False
    
    recent = candles[-lookback:]
    
    # Check if any candle broke through the level
    went_through = False
    for c in recent:
        high = float(c[2])
        low = float(c[3])
        if high > level or low < level:
            went_through = True
            break
    
    if not went_through:
        return False
    
    # Check if current candle is back beyond the level (sweeping complete)
    current_close = float(candles[-1][4])  # Close price
    current_high = float(candles[-1][2])   # High
    current_low = float(candles[-1][3])    # Low
    
    # Sweep confirmed if price crossed level and is now back on other side
    for c in recent[:-1]:
        high = float(c[2])
        low = float(c[3])
        if high > level and current_close < level and current_low < level:
            return True
        if low < level and current_close > level and current_high > level:
            return True
    
    return False


def detect_break_of_structure(candles_5m, candles_1h, direction):
    """
    Detect break of structure on 5m chart
    direction: 'up' = break above resistance, 'down' = break below support
    """
    if len(candles_5m) < 10:
        return False
    
    recent_5m = candles_5m[-10:]
    
    if direction == 'up':
        # For upside break: need higher high than recent structure
        recent_highs = [float(c[2]) for c in recent_5m[:-1]]
        current_high = float(candles_5m[-1][2])
        max_recent_high = max(recent_highs)
        
        # Break of structure: current high > all recent highs
        return current_high > max_recent_high
    
    else:  # direction == 'down'
        # For downside break: need lower low than recent structure
        recent_lows = [float(c[3]) for c in recent_5m[:-1]]
        current_low = float(candles_5m[-1][3])
        min_recent_low = min(recent_lows)
        
        # Break of structure: current low < all recent lows
        return current_low < min_recent_low


def is_above_level(price, level):
    """Check if price is above level"""
    return float(price) > float(level)


def is_below_level(price, level):
    """Check if price is below level"""
    return float(price) < float(level)


def calculate_signals(candles_1h, candles_5m, prev_day_high, prev_day_low):
    """
    Calculate trading signals based on daily levels, liquidity sweep, and break of structure
    
    Args:
        candles_1h: 1-hour candles for daily reference
        candles_5m: 5-minute candles for entry signals
        prev_day_high: Previous day's highest high
        prev_day_low: Previous day's lowest low
    
    Returns:
        {
            'long_signal': bool,
            'short_signal': bool,
            'entry_price': float,
            'sl_price': float,  # Stop loss
            'tp_price': float   # Take profit
        }
    """
    result = {
        'long_signal': False,
        'short_signal': False,
        'entry_price': 0,
        'sl_price': 0,
        'tp_price': 0
    }
    
    if not candles_5m or not candles_1h:
        return result
    
    current_price = float(candles_5m[-1][4])  # Close price of latest 5m candle
    
    # Get recent swing high/low for break of structure
    swing_high, swing_low = get_swing_high_low(candles_5m, lookback=20)
    
    if swing_high is None or swing_low is None:
        return result
    
    # --- UPSIDE SCENARIO: Price breaks above previous day high ---
    if is_above_level(current_price, prev_day_high):
        # Check for liquidity sweep through previous day high
        if detect_liquidity_sweep(candles_5m, prev_day_high, lookback=10):
            # Check for break of structure on 5m
            if detect_break_of_structure(candles_5m, candles_1h, direction='up'):
                # Signal SHORT: price went above daily high, swept liquidity, broke structure
                # TP at previous day low, SL at recent high
                result['short_signal'] = True
                result['entry_price'] = current_price
                result['sl_price'] = swing_high  # Recent high as stop loss
                result['tp_price'] = prev_day_low  # Previous day low as take profit
    
    # --- DOWNSIDE SCENARIO: Price breaks below previous day low ---
    elif is_below_level(current_price, prev_day_low):
        # Check for liquidity sweep through previous day low
        if detect_liquidity_sweep(candles_5m, prev_day_low, lookback=10):
            # Check for break of structure on 5m
            if detect_break_of_structure(candles_5m, candles_1h, direction='down'):
                # Signal LONG: price went below daily low, swept liquidity, broke structure
                # TP at previous day high, SL at recent low
                result['long_signal'] = True
                result['entry_price'] = current_price
                result['sl_price'] = swing_low  # Recent low as stop loss
                result['tp_price'] = prev_day_high  # Previous day high as take profit
    
    return result


def get_daily_levels(candles_1h):
    """
    Extract previous day's high and low from 1h chart
    Assumes candles are sorted newest to oldest or oldest to newest
    """
    if len(candles_1h) < 24:
        return None, None
    
    # Get candles from roughly 24 hours ago
    # Each candle is 1 hour, so 24 candles = 1 day
    day_candles = candles_1h[-24:-1] if len(candles_1h) > 24 else candles_1h[:-1]
    
    if not day_candles:
        return None, None
    
    highs = [float(c[2]) for c in day_candles]
    lows = [float(c[3]) for c in day_candles]
    
    prev_day_high = max(highs)
    prev_day_low = min(lows)
    
    return prev_day_high, prev_day_low
