# SMC Integration Reference

## Source
Researched from https://github.com/starckyang/smc_quant (starckyang)

## SMC Concepts Implemented

### Order Block (OB)
- **Bullish OB**: Last bearish candle (close < open) before a strong upward move where the next candle breaks above
- **Bearish OB**: Last bullish candle (close > open) before a strong downward move where the next candle breaks below
- **Strength**: Calculated from volume ratio and subsequent move magnitude

### Fair Value Gap (FVG)
- **Bullish FVG**: Low of current candle > High of candle 2 periods ago (gap up)
- **Bearish FVG**: High of current candle < Low of candle 2 periods ago (gap down)
- Minimum gap size: 0.1% (half of min_swing_size)

### Break of Structure (BoS) / Change of Character (CHoCH)
- **BoS up**: Price breaks previous swing high while already in uptrend
- **BoS down**: Price breaks previous swing low while already in downtrend
- **CHoCH up**: Price breaks previous swing high while in downtrend (trend reversal)
- **CHoCH down**: Price breaks previous swing low while in uptrend (trend reversal)

## Label Generation Logic
1. Find active OB (within last 50 candles, strength >= min_strength)
2. Check if price is in OB zone (with buffer)
3. Validate with forward horizon: price must move in OB direction by >0.5% and >1.5x the opposite move
4. Resolve conflicts: if LONG and SHORT signals are adjacent, zero out the weaker one

## SMC Features (12 total)
| Feature | Description |
|---------|-------------|
| dist_to_swing_high | Distance from close to nearest swing high |
| dist_to_swing_low | Distance from close to nearest swing low |
| active_bullish_fvg | Count of active bullish FVGs in last 20 candles |
| active_bearish_fvg | Count of active bearish FVGs in last 20 candles |
| fvg_count_20 | Total FVGs in last 20 candles |
| active_bullish_ob | Count of active bullish OBs in last 50 candles |
| active_bearish_ob | Count of active bearish OBs in last 50 candles |
| ob_strength | Strength of strongest active OB |
| dist_to_ob | Distance from close to nearest OB midpoint |
| trend_direction | 1=uptrend, -1=downtrend, 0=neutral |
| structure_break | 1=BoS up, -1=BoS down (within last 10 candles) |

## Typical Label Distribution
- NEUTRAL: ~97%
- LONG: ~1-1.5%
- SHORT: ~1-1.5%

This is normal — SMC setups are rare by design.

## Performance
- Full detection on 105k rows: ~30-60s
- Run ONCE on full dataset, not inside CV loops
- Cache results to avoid recomputation

## Integration Points
1. Replace `build_labels()` in `train_btcusdt_signals.py` with `SMCLabelGenerator`
2. Add SMC features to feature set in `engineer_features()`
3. Adjust class weights for imbalanced labels
